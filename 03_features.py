import pandas as pd
from rdkit import Chem
from rdkit.Chem import Descriptors

df = pd.read_csv("data/tg.csv")
df = df[["PSMILES", "labels.Exp_Tg(K)"]]
df.columns = ["psmiles", "tg"]

def describe(psmiles):
    mol = Chem.MolFromSmiles(psmiles)
    rot = Descriptors.NumRotatableBonds(mol)
    return pd.Series({
        "mass": Descriptors.MolWt(mol),
        "rings": Descriptors.NumAromaticRings(mol),
        "rot": rot,
        "rot_frac": rot / mol.GetNumHeavyAtoms(),
        "hbd": Descriptors.NumHDonors(mol),
        "tpsa": Descriptors.TPSA(mol),
    })

X = df["psmiles"].apply(describe)
X["tg"] = df["tg"]

print(X.head())
print(X.corr()["tg"])

X.to_csv("data/features.csv", index=False)