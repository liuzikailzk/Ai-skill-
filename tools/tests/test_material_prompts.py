import hashlib
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import query_materials as materials


class MaterialPromptTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)
        self.write(materials.LIBRARY+'/index.json',{'categories':[{'id':c,'index_path':materials.LIBRARY+'/'+c+'/index.json'} for c in materials.CATEGORIES]})
        for category in materials.CATEGORIES:
            self.write(materials.LIBRARY+'/'+category+'/index.json',{'category':category,'entries':[],'pending_records':[]})

    def write(self,path,data):
        p=self.root/path;p.parent.mkdir(parents=True,exist_ok=True)
        p.write_text(json.dumps(data,ensure_ascii=False),encoding='utf-8')

    def add(self,pending=False):
        path=('pending-review/test' if pending else materials.LIBRARY+'/covers')+'/example.txt'
        p=self.root/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text('七人群像原样最终词',encoding='utf-8')
        card=materials.LIBRARY+'/covers/example.md';c=self.root/card;c.parent.mkdir(parents=True,exist_ok=True);c.write_text('用户反馈与认可范围',encoding='utf-8')
        entry={'id':'MAT-COVER-TEST','title':'七人封面','category':'covers','status':materials.PENDING if pending else materials.ACCEPTED,
               'summary':'文本测试夹具，不是真实案例','tags':['七人','群像'],'prompt_path':path,'card_path':card,
               'prompt_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'prompt_provenance':'assistant_reverse_analysis_not_historical_original' if pending else 'user_submitted_final',
               'recognition':{'quote':'这是最终版，收录'}}
        self.write(materials.LIBRARY+'/covers/index.json',{'category':'covers','entries':[] if pending else [entry],'pending_records':[entry] if pending else []})
        return entry

    def test_pending_cannot_be_used_as_accepted_reference(self):
        self.add(pending=True)
        self.assertEqual(materials.search('七人',root=self.root)['matches'],[])
        result=materials.search('七人',include_pending=True,root=self.root)
        self.assertEqual(result['matches'][0]['status'],materials.PENDING)
        self.assertEqual(result['prompt_bodies_read'],0)

    def test_final_prompt_is_searchable_without_loading_body(self):
        e=self.add()
        result=materials.search('七人群像',category='covers',root=self.root)
        self.assertEqual(result['matches'][0]['prompt_sha256'],e['prompt_sha256'])
        self.assertNotIn('prompt',result['matches'][0])
        self.assertEqual(materials.validate(self.root)['accepted'],1)

    def test_empty_clothing_category_does_not_invent_examples(self):
        self.add()
        self.assertEqual(materials.search('七人',category='costumes',root=self.root)['matches'],[])

    def test_changed_prompt_cannot_silently_replace_approved_text(self):
        e=self.add();(self.root/e['prompt_path']).write_text('助手另写的版本',encoding='utf-8')
        with self.assertRaisesRegex(ValueError,'hash mismatch'):
            materials.validate(self.root)

    def test_reconstruction_cannot_be_promoted_without_user_confirmation(self):
        e=self.add();e['prompt_provenance']='assistant_reverse_analysis_not_historical_original'
        self.write(materials.LIBRARY+'/covers/index.json',{'category':'covers','entries':[e],'pending_records':[]})
        with self.assertRaisesRegex(ValueError,'Unconfirmed'):
            materials.validate(self.root)


if __name__=='__main__':
    unittest.main()
