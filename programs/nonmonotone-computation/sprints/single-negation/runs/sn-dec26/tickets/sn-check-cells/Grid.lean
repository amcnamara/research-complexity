import Std

/- One block at one fixed weight prefix. Scores are scaled by 16.
   Choose a row and a column. The intersection carries the bit.
   The four positions on neither line may be set freely. -/
namespace CellGrid

def unit (cross a b c d : Bool) : Nat :=
  (if cross then 32 else 16) / (2 ^ (a.toNat + b.toNat + c.toNat + d.toNat))

def total (a b c d e f g h i : Bool) : Nat :=
  unit a e f h i + unit b d f g i + unit c d e g h +
  unit d b c h i + unit e a c g i + unit f a b g h +
  unit g b c e f + unit h a c d f + unit i a b d e

set_option maxRecDepth 4096 in
set_option maxHeartbeats 4000000 in
theorem moment : ∀ a b c d e f g h i : Bool,
    total a b c d e f g h i ≤
    if a || b || c || d || e || f || g || h || i then 128 else 144 := by
  decide

-- With the chosen row and column placed first, the lower and upper
-- words below both decode to x. Every intermediate word does as well.
def decode (a b c d e f g h i : Bool) :=
  (a && b && c) || (d && e && f) || (g && h && i)

theorem endpoints (x : Bool) :
    decode x x x false false false false false false = x ∧
    decode x true true x true true x true true = x := by
  cases x <;> decide

theorem freeBits (x p q r s : Bool) :
    decode x true true false p q false r s = x := by
  cases x <;> rfl

theorem remaining (cross free D : Nat) (h : cross ≤ free + D) :
    cross - min cross D ≤ free := by omega

#print axioms moment
#print axioms endpoints
#print axioms freeBits
#print axioms remaining
end CellGrid
