from rdkit import Chem
from rdkit.Chem import Descriptors

mol = Chem.MolFromSmiles("[*]CC[*]")

print("masa:", Descriptors.MolWt(mol))
print("anillos aromaticos:", Descriptors.NumAromaticRings(mol))
print("enlaces que giran:", Descriptors.NumRotatableBonds(mol))