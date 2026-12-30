import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.Tactic.Linarith

namespace Displacement
variable {K E L : Type*} [Field K] [AddCommGroup E] [Module K E]
    [AddCommGroup L] [Module K L]

/-- An annihilated tuple reading at a nonzero direction determines its scalar label. -/
theorem separate (a b : K) (v : E) (hv : v ≠ 0) (h : (a - b) • v = 0) :
    a = b :=
  sub_eq_zero.mp ((smul_eq_zero.mp h).resolve_right hv)

/-- A right shift produces only translates of the first residual beyond the
    original row space. Here U is a candidate space containing those translates. -/
theorem growth (T : E →ₗ[K] E) (S R U : Submodule K E)
    (base : ∀ x ∈ S, T x ∈ S ⊔ R) (s : S ≤ U) (k : ℕ)
    (inc : ∀ i < k, ∀ x ∈ R, (T ^ i) x ∈ U) :
    ∀ x ∈ S, (T ^ k) x ∈ U := by
  induction k with
  | zero =>
      intro x hx
      simpa using s hx
  | succ k ih =>
      intro x hx
      obtain ⟨a, ha, b, hb, hab⟩ := Submodule.mem_sup.mp (base x hx)
      rw [pow_succ]
      change (T ^ k) (T x) ∈ U
      rw [← hab, map_add]
      exact U.add_mem (ih (fun i hi => inc i (Nat.lt_succ_of_lt hi)) a ha)
        (inc k (Nat.lt_succ_self _) b hb)

/-- The next row in a chain after prior entries vanish. -/
theorem chain (f : E →ₗ[K] L) (T : E →ₗ[K] E)
    (alpha : K) (x y : E) (h : T x = alpha • x + y) :
    f (T x) - alpha • f x = f y := by
  rw [h, map_add, map_smul, add_sub_cancel_left]

/-- The extra probe is determined at each binary face. -/
theorem switch (a x z : ℚ) (ha : a = 0 ∨ a = 1)
    (h : -a ≤ z ∧ z ≤ a) (g : -(1-a) ≤ z-x ∧ z-x ≤ 1-a) :
    z = a*x := by
  rcases ha with rfl|rfl <;> simp <;> linarith

#print axioms separate
#print axioms growth
#print axioms chain
#print axioms switch
end Displacement
