import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Union
import Mathlib.Data.Finset.SDiff
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RepeatedSlack

/-- The reversed old slack removes both intercepts at once. -/
theorem transpose (a b x y t : ℝ) :
    2*t*(a-(b+y)) + 2*t*(b-(a-x)) = 2*t*(x-y) := by ring

/-- The old forward and reverse contributions at a mismatched bit can be
    completed to a common charge using separate endpoint payments. -/
theorem pad (r x y m : ℝ) (hx : x ≤ m) (hy : -y ≤ m) :
    0 ≤ m-x ∧ 0 ≤ m+y ∧
    r + (x-y) + (m-x) + (m+y) = r + 2*m := by
  refine ⟨by linarith, by linarith, ?_⟩
  ring

/-- Two rank-one products realize one bilinear term with no linear terms. -/
theorem double (f g u v e : ℝ) (hf : |e*u| ≤ f) (hg : |e*v| ≤ g) :
    0 ≤ f+e*u ∧ 0 ≤ g+e*v ∧ 0 ≤ f-e*u ∧ 0 ≤ g-e*v ∧
    ((f+e*u)*(g+e*v)+(f-e*u)*(g-e*v))/2 = f*g + e^2*(u*v) := by
  rw [abs_le] at hf hg
  refine ⟨by linarith [hf.1], by linarith [hg.1], by linarith [hf.2],
    by linarith [hg.2], ?_⟩
  ring

/-- One distance direction pays only for missing and added slots on
    their respective endpoints. -/
theorem repair {α : Type*} [DecidableEq α] (a b a' b' : Finset α) :
    (a \ b).card ≤ (a \ a').card + (a' \ b').card + (b' \ b).card := by
  have sub : a \ b ⊆ ((a \ a') ∪ (a' \ b')) ∪ (b' \ b) := by
    intro i hi
    obtain ⟨ha, hb⟩ := Finset.mem_sdiff.mp hi
    by_cases ha' : i ∈ a'
    · by_cases hb' : i ∈ b'
      · exact Finset.mem_union_right _ (Finset.mem_sdiff.mpr ⟨hb', hb⟩)
      · exact Finset.mem_union_left _ (Finset.mem_union_right _ (Finset.mem_sdiff.mpr ⟨ha', hb'⟩))
    · exact Finset.mem_union_left _ (Finset.mem_union_left _ (Finset.mem_sdiff.mpr ⟨ha, ha'⟩))
  exact (Finset.card_le_card sub).trans ((Finset.card_union_le _ _).trans
    (Nat.add_le_add_right (Finset.card_union_le _ _) _))

/-- A short approximation between two close masks forces many cycles. -/
theorem many_cycles (m q c t e d : ℝ) (hq : 0 < q)
    (cost : 2*q*(m-c) ≤ 2*t + e + d) : m - (t + (e+d)/2)/q ≤ c := by
  rw [sub_le_comm, le_div_iff₀ hq]
  linarith

#print axioms transpose
#print axioms pad
#print axioms double
#print axioms repair
#print axioms many_cycles
end RepeatedSlack
