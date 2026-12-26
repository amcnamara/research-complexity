import Std

namespace Unmasked.Sparse

/-- At the lower endpoint w of an edge, clearing t-p or more ones
leaves at most w-t positions in addition to a surviving p-subset. -/
theorem miss (p t w top start d freed rest extra marked lost cap : Nat)
    (anchor : p ≤ t) (placed : start ≤ t) (edge : w+1 ≤ top)
    (span : top ≤ start + d) (split : freed + rest = w)
    (guard : t-p ≤ freed) (residue : rest = p + extra)
    (small : marked ≤ cap) (account : lost ≤ 1 + marked + extra) :
    rest ≤ p + d ∧ lost ≤ cap + d := by omega

variable {I : Type}

def Incl (x y : I → Prop) := ∀ v, x v → y v
def withoutPoint (x : I → Prop) (v : I) := fun u => x u ∧ u ≠ v

/-- Retaining a witness at an upper endpoint retains the same pivotal deletion. -/
theorem pivotal (h : (I → Prop) → Prop)
    (mono : ∀ x y, Incl x y → h x → h y)
    (w z y : I → Prop) (v : I) (good : h w) (keep : Incl w z)
    (within : Incl z y) (bad : ¬h (withoutPoint y v)) : h z ∧ z v ∧ ¬ h (withoutPoint z v) := by
  have yes := mono w z keep good
  refine ⟨yes, ?_, ?_⟩
  · apply Classical.byContradiction
    intro hv
    apply bad
    apply mono z _ _ yes
    intro u hu
    exact ⟨within u hu, fun e => hv (e ▸ hu)⟩
  · intro hz
    apply bad
    apply mono _ _ _ hz
    intro u hu
    exact ⟨within u hu.1, hu.2⟩

#print axioms miss
#print axioms pivotal
end Unmasked.Sparse
