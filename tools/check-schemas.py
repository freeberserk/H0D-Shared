"""Optional developer validation. Requires jsonschema==4.26.0 (not a runtime dependency)."""
from pathlib import Path
import json
from jsonschema import Draft202012Validator
root=Path(__file__).resolve().parents[1]
files=sorted((root/'schemas').glob('*.json'))
for file in files:
    Draft202012Validator.check_schema(json.loads(file.read_text()))
print(f'{len(files)} JSON schemas validate against Draft 2020-12 metaschema')
def validator(name):
    return Draft202012Validator(json.loads((root/'schemas'/f'{name}.schema.json').read_text()))
issue={'code':'VERIFICATION_FAILED','message':'failure','details':{}}
result={'ok':False,'status':'partial','operationId':'operation-1','data':None,'warnings':[],'errors':[issue],'createdUuids':['Actor.a'],'updatedUuids':[]}
validator('operation-result').validate(result)
assert not validator('operation-result').is_valid({**result,'ok':True})
assert not validator('operation-result').is_valid({**result,'errors':[]})
status={'moduleId':'h0d-test','state':'ready','moduleVersion':'0.3.0','contractVersion':'1.0.0','capabilities':['lookup'],'unavailableCapabilities':[],'errors':[]}
validator('module-status').validate(status)
assert not validator('module-status').is_valid({**status,'state':'failed'})
print('5 schema fixture checks passed; cross-field runtime checks also covered in Node')
