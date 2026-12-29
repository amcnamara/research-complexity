import Mathlib.Data.Set.Basic
import Mathlib.Data.Nat.Basic

namespace Cuts

/-- Per-edge inequality for the two differences, without a
hypothesis on the two older cut sizes. -/
def across (a b : Bool) : ℕ := (a ^^ b).toNat

theorem differences (a b c d : Bool) :
    across (a && !c) (b && !d) + across (c && !a) (d && !b) ≤
       across a b + across c d := by
  revert a b c d
  decide

theorem chooseSide (a b c d k : ℕ)
    (le : c + d ≤ a + b) (u : a ≤ k) (v : b ≤ k) : c ≤ k ∨ d ≤ k := by omega

/-- Removing the overlap on either side keeps the union. -/
theorem replace {I : Type} (A B : Set I) : (A \ B) ∪ B = A ∪ B := by
  ext x
  simp only [Set.mem_union, Set.mem_diff]
  tauto

/-- At a free incidence the value requested by the other side
can always be supplied, even if both sides are free. -/
theorem glue (a b : Bool) (L R : Bool → Prop) (ha : L a) (hb : R b)
    (ok : a = b ∨ (∀ z, L z) ∨ (∀ z, R z)) :
    ∃ z, L z ∧ R z := by
  rcases ok with h|h|h
  · exact ⟨a, ha, h.symm ▸ hb⟩
  · exact ⟨b,h b,hb⟩
  · exact ⟨a,ha,h a⟩

theorem separator (s t d w : ℕ) (sep : s ≤ t + w)
    (small : t ≤ d * w) : s ≤ (d+1)*w := by
  rw [Nat.add_mul, Nat.one_mul]
  omega

#print axioms differences
#print axioms chooseSide
#print axioms replace
#print axioms glue
#print axioms separator
end Cuts
