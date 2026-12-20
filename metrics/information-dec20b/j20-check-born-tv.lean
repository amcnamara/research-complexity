import Mathlib.Data.Real.Archimedean
import Mathlib.Order.ConditionallyCompleteLattice.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp

namespace BornTvCheck

/-- The reversed step is determined by one common count and two tests. -/
theorem reverseStep (c a : ℝ) :
    c-a = 3*(c-a/2)-2*(c-a/4) := by linarith

/-- A cone of nonnegative test pairs cannot admit the reversed step
    if it contains a strict increase. No closure hypothesis is used. -/
theorem noCone (C : ℝ → ℝ → Prop)
    (pos : ∀ p q, C p q → 0 ≤ p)
    (scale : ∀ p q t, C p q → 0 < t → C (t*p) (t*q))
    (step : ∀ p q, C p q → C (3*p-2*q) p)
    (p q : ℝ) (h : C p q) (hpq : p < q) : False := by
  let S : Set ℝ := {x | C x (x+1)}
  have d : 0 < q-p := by linarith
  have hn : S.Nonempty := by
    refine ⟨(q-p)⁻¹*p, ?_⟩
    have hq : (q-p)⁻¹*p+1 = (q-p)⁻¹*q := by field_simp
    change C _ _
    rw [hq]
    exact scale _ _ _ h (inv_pos.mpr d)
  have hb : 0 ∈ lowerBounds S := fun x hx => pos x (x+1) hx
  have hi : 0 ≤ sInf S := le_csInf hn hb
  have hm : 2*(sInf S+1) ≤ sInf S := by
    apply le_csInf hn
    intro x hx
    have he := scale _ _ (1/2) (step x (x+1) hx) (by norm_num)
    have h' : x/2-1 ∈ S := by
      change C (x/2-1) (x/2-1+1)
      convert he using 1 <;> linarith
    linarith [csInf_le (show BddBelow S from ⟨0,hb⟩) h']
  linarith

#print axioms reverseStep
#print axioms noCone
end BornTvCheck
