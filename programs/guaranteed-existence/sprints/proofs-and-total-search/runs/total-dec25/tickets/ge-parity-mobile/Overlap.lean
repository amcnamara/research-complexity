import Fibers

/-! A different intersection can be used at every nonzero coefficient.
After expansion all coefficients see the same tests on the ambient space. -/
namespace Mobile
open Module Finset
open scoped Classical
noncomputable section
attribute [local instance] Fintype.ofFinite
variable {V X I : Type} [AddCommGroup V] [Module K V] [Finite V] [Fintype X] [Fintype I]
variable {k j : ℕ}

def masked (Y : X → Set V) (p : Maps V j) (x : X) := test j (p '' Y x)

theorem expand (Y : X → Set V) (f u : X → ℝ) (C : Submodule K V)
    (size : finrank K V ≤ k) (supp : ∀ x, f x ≠ 0 → (Y x).Nonempty)
    (orth : (∑ x, if (Y x ∩ C).Nonempty then u x * f x else 0) = 0) :
    cf u f = ∑ d ∈ range k, avg (fun p : Maps (V ⧸ C) (d+1) =>
      cf u (fun x => masked Y (p.comp C.mkQ) x * f x)) := by
  have e (x : X) : u x * f x =
      (if (Y x ∩ C).Nonempty then u x * f x else 0) +
      ∑ d ∈ range k, avg (fun p : Maps (V ⧸ C) (d+1) =>
        u x * (masked Y (p.comp C.mkQ) x * f x)) := by
    by_cases zero : f x = 0
    · simp [zero,avg]
    have h := mask C (Y x) (supp x zero) size
    have empty (Z : Set (Vec 0)) : test 0 Z = 0 :=
      Classical.byContradiction fun nz => (Nat.lt_irrefl 0) (support nz).1
    rw [sum_range_succ'] at h
    simp only [empty,avg,sum_const_zero,zero_div,add_zero] at h
    have dist (d : ℕ) : avg (fun p : Maps (V ⧸ C) (d+1) =>
        u x * (masked Y (p.comp C.mkQ) x * f x)) =
        (u x * f x) * ((∑ p : Maps (V ⧸ C) (d+1), test (d+1) ((p.comp C.mkQ) '' Y x)) /
          (Fintype.card (Maps (V ⧸ C) (d+1)) : ℝ)) := by
      simp only [avg,masked,← sum_mul,← mul_sum]; ring
    simp_rw [dist]
    rw [← mul_sum,h]
    split <;> ring
  unfold cf
  rw [sum_congr rfl (fun x _ => e x),sum_add_distrib,orth,zero_add,sum_comm]
  apply sum_congr rfl
  intro d _
  simp only [avg,div_eq_mul_inv,← sum_mul]
  rw [sum_comm]

theorem squares {J : Type} (T : Finset J) (f : J → ℝ) :
    (∑ i ∈ T, f i)^2 ≤ T.card * ∑ i ∈ T, f i^2 := by
  simpa using sum_mul_sq_le_sq_mul_sq T (fun _ => (1:ℝ)) f

theorem avg_sq {J : Type} [Finite J] [Nonempty J] (g : J → ℝ) :
    (avg g)^2 ≤ ∑ i, g i ^ 2 := by
  have pos : (1:ℝ) ≤ Fintype.card J := by exact_mod_cast Fintype.card_pos
  rw [avg,div_pow,div_le_iff₀ (by positivity)]
  exact (squares univ g).trans (by
    rw [card_univ,mul_comm]
    exact mul_le_mul_of_nonneg_left (by nlinarith) (by positivity))

def charge (Y : X → Set V) (f u : X → ℝ) (C : Submodule K V) (p : Maps V j) : ℝ :=
  if cf u f ≠ 0 ∧ C ≤ LinearMap.ker p then cf u (fun x => masked Y p x * f x)^2 else 0

theorem shared (Y : X → Set V) (f u : X → ℝ) (C : Submodule K V)
    (size : finrank K V ≤ k) (supp : ∀ x, f x ≠ 0 → (Y x).Nonempty)
    (orth : cf u f ≠ 0 → (∑ x, if (Y x ∩ C).Nonempty then u x * f x else 0) = 0) :
    cf u f ^ 2 ≤ k * ∑ d ∈ range k, ∑ p : Maps V (d+1), charge Y f u C p := by
  by_cases nz : cf u f ≠ 0
  · rw [expand Y f u C size supp (orth nz)]
    refine (squares _ _).trans ?_
    rw [card_range]
    apply mul_le_mul_of_nonneg_left _ (by positivity)
    apply sum_le_sum
    intro d _
    let inj (p : Maps (V ⧸ C) (d+1)) := p.comp C.mkQ
    have hi : Function.Injective inj := by
      intro p q e
      apply LinearMap.ext
      intro x
      obtain ⟨y,rfl⟩ := C.mkQ_surjective x
      exact DFunLike.congr_fun e y
    refine (avg_sq _).trans (le_trans (b := ∑ p ∈ univ.image inj, charge Y f u C p) ?_ ?_)
    · rw [sum_image hi.injOn]
      apply sum_le_sum
      intro p _
      have h : C ≤ LinearMap.ker (inj p) := by
        intro y hy
        have hc : C.mkQ y = 0 := (Submodule.Quotient.mk_eq_zero C).mpr hy
        simp [LinearMap.mem_ker,inj,hc]
      rw [charge,if_pos ⟨nz,h⟩]
    exact sum_le_sum_of_subset_of_nonneg (subset_univ _) fun i _ _ =>
      by unfold charge; split <;> positivity
  simp [charge,not_ne_iff.mp nz]

#print axioms Mobile.shared
end
end Mobile
