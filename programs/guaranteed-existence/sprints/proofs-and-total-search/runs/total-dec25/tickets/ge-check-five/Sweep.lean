import Mathlib.LinearAlgebra.Lagrange
import Mathlib.NumberTheory.Bernoulli
import Mathlib.Data.Rat.Cast.CharZero
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Tactic.Ring

/-! Ordered rank completion by successive line corrections over the rationals.
J is the whole rank interval and S is a common set of interpolation nodes
while a preceding coordinate varies. All arrays use zero extension. -/

namespace RankSweep

open Finset Polynomial

variable {J S : Finset ℕ}

private theorem inj (S : Finset ℕ) : Set.InjOn (fun i : ℕ => (i : ℚ)) S :=
  Nat.cast_injective.injOn

noncomputable def basis (S : Finset ℕ) (x : ℕ) : ℚ[X] :=
  Lagrange.basis S (fun i => (i : ℚ)) x

noncomputable def project (J S : Finset ℕ) (r : ℕ → ℚ) (x : ℕ) : ℚ :=
  if x ∈ S then ∑ y ∈ J, r y * (basis S x).eval (y : ℚ) else 0

/-- Even when the line is shorter than the grid, no residual mass
escapes the allowed suffix of the interval. -/
theorem support {a b h x : ℕ} {r : ℕ → ℚ}
    (hr : ∀ y ∈ J, r y ≠ 0 → a ≤ y ∧ y < h)
    (hx : project J (Ico (h-b) h) r x ≠ 0) : a ≤ x ∧ x < h := by
  unfold project at hx
  split at hx
  next hs =>
    have hxs := mem_Ico.mp hs
    refine ⟨?_, hxs.2⟩
    by_contra hn
    apply hx
    refine sum_eq_zero ?_
    intro y hy
    by_cases he : r y = 0
    · rw [he, zero_mul]
    obtain ⟨ha, ht⟩ := hr y hy he
    have hy' : y ∈ Ico (h-b) h := mem_Ico.mpr ⟨by omega, ht⟩
    have hxy : x ≠ y := by omega
    exact mul_eq_zero_of_right _ (Lagrange.eval_basis_of_ne (v := fun i : ℕ => (i : ℚ)) hxy hy')
  next => exact False.elim (hx rfl)

private theorem interpolate {p : ℚ[X]} (hp : p.natDegree < S.card) (y : ℕ) :
    ∑ x ∈ S, p.eval (x : ℚ) * (basis S x).eval (y : ℚ) = p.eval (y : ℚ) := by
  have he := Lagrange.eq_interpolate (f := p) (inj S)
    (degree_le_natDegree.trans_lt (Nat.cast_lt.mpr hp))
  have hv := congrArg (eval (y : ℚ)) he.symm
  simpa only [Lagrange.interpolate_apply, eval_finset_sum, eval_mul, eval_C, basis] using hv

theorem project_moment (sub : S ⊆ J) (r : ℕ → ℚ) {p : ℚ[X]} (hp : p.natDegree < S.card) :
    ∑ x ∈ J, project J S r x * p.eval (x : ℚ) =
      ∑ y ∈ J, r y * p.eval (y : ℚ) := by
  rw [← sum_subset sub (fun x _ hx => by simp [project, hx])]
  calc
    _ = ∑ x ∈ S, ∑ y ∈ J, r y * (p.eval (x : ℚ) * (basis S x).eval (y : ℚ)) := by
      refine sum_congr rfl ?_
      intro x hx
      rw [project, if_pos hx, sum_mul]
      exact sum_congr rfl fun y _ => by ring
    _ = _ := by
      rw [sum_comm]
      refine sum_congr rfl ?_
      intro y _
      rw [← mul_sum, interpolate hp]

noncomputable def repair (J S : Finset ℕ) (H B : ℕ → ℚ) (x : ℕ) :=
  H x + project J S (fun y => B y - H y) x

/-- The newly prescribed moments are exact. B is the full-gap target line. -/
theorem fit (sub : S ⊆ J) (H B : ℕ → ℚ) {p : ℚ[X]} (hp : p.natDegree < S.card) :
    ∑ x ∈ J, repair J S H B x * p.eval (x : ℚ) =
      ∑ x ∈ J, B x * p.eval (x : ℚ) := by
  simp only [repair, add_mul, sum_add_distrib]
  rw [project_moment sub _ hp]
  simp only [sub_mul, sum_sub_distrib, add_sub_cancel]

/-- For any earlier test g, double contraction against the new target B
must agree with contraction against the already prescribed earlier moment A.
Then adding all the corrections simultaneously preserves A. -/
theorem preserve (H B : ℕ → ℕ → ℚ) (g A : ℕ → ℚ)
    (old : ∀ y ∈ J, ∑ z ∈ J, g z * H z y = A y)
    (agree : ∀ p : ℚ[X], p.natDegree < S.card →
      ∑ z ∈ J, g z * ∑ y ∈ J, B z y * p.eval (y : ℚ) =
        ∑ y ∈ J, A y * p.eval (y : ℚ))
    {x : ℕ} (hx : x ∈ J) :
    ∑ z ∈ J, g z * repair J S (H z) (B z) x = A x := by
  simp only [repair, mul_add, sum_add_distrib, old x hx, add_eq_left]
  by_cases he : x ∈ S
  · have hd : (basis S x).natDegree < S.card := by
      rw [basis, Lagrange.natDegree_basis (inj S) he]
      exact Nat.sub_lt (card_pos.mpr ⟨x, he⟩) Nat.one_pos
    simp only [project, if_pos he, sub_mul, sum_sub_distrib, mul_sub]
    rw [agree _ hd, sub_eq_zero]
    simp_rw [mul_sum, ← mul_assoc]
    rw [sum_comm (s := J) (t := J)]
    refine sum_congr rfl ?_
    intro y hy
    rw [← sum_mul, old y hy]
  · simp [project, he]

/- Discrete integration using Mathlib's sum of powers formula. -/
private noncomputable def powerSum (k : ℕ) : ℚ[X] :=
  ∑ i ∈ range (k+1), C (_root_.bernoulli i * (k+1).choose i / (k+1 : ℚ)) * X^(k+1-i)

private theorem eval_powerSum (n k : ℕ) :
    (powerSum k).eval (n : ℚ) = ∑ j ∈ range n, (j : ℚ)^k := by
  rw [_root_.sum_range_pow, powerSum, eval_finset_sum]
  exact sum_congr rfl fun _ _ => by rw [eval_mul, eval_C, eval_pow, eval_X, div_mul_eq_mul_div]

private noncomputable def integral (p : ℚ[X]) : ℚ[X] :=
  ∑ k ∈ range (p.natDegree+1), C (p.coeff k) * powerSum k

private theorem degree_integral (p : ℚ[X]) :
    (integral p).natDegree ≤ p.natDegree+1 := by
  apply natDegree_sum_le_of_forall_le
  intro k hk
  refine (natDegree_C_mul_le _ _).trans ?_
  apply natDegree_sum_le_of_forall_le
  intro i _
  exact (natDegree_C_mul_le _ _).trans ((natDegree_X_pow_le _).trans
    ((Nat.sub_le _ _).trans (Nat.succ_le_of_lt (mem_range.mp hk))))

private theorem eval_integral (p : ℚ[X]) (n : ℕ) :
    (integral p).eval (n : ℚ) = ∑ i ∈ range n, p.eval (i : ℚ) := by
  simp only [integral, eval_finset_sum, eval_mul, eval_C, eval_powerSum, mul_sum]
  rw [sum_comm]
  refine sum_congr rfl ?_
  intro i _
  have he := congrArg (eval (i : ℚ)) p.as_sum_range_C_mul_X_pow.symm
  simpa only [eval_finset_sum, eval_mul, eval_C, eval_pow, eval_X] using he

/-- The two orders of contraction in the same gap. The preceding level
supplies moments up to degree 2*b-1, the new level uses degrees below b. -/
theorem sameGap (a h b : ℕ) (w : ℕ → ℚ) (c : ℚ)
    (prior : ∀ r : ℚ[X], r.natDegree < 2*b →
      ∑ x ∈ Ico a h, w x * r.eval (x : ℚ) = c * ∑ x ∈ Ico a h, r.eval (x : ℚ))
    (p q : ℚ[X]) (hp : p.natDegree < b) (hq : q.natDegree < b) :
    (∑ y ∈ Ico a h, w y * q.eval (y : ℚ) *
      ∑ x ∈ Ico a h, if x < y then p.eval (x : ℚ) else 0) =
    (∑ x ∈ Ico a h, w x * p.eval (x : ℚ) *
      ∑ y ∈ Ico a h, if x < y then q.eval (y : ℚ) else 0) := by
  let F := integral p - C ((integral p).eval (a : ℚ))
  let G := C ((integral q).eval (h : ℚ)) - integral q - q
  have hf : F.natDegree ≤ b := by
    unfold F
    refine (natDegree_sub_le _ _).trans (max_le ?_ ?_)
    · exact (degree_integral p).trans hp
    · simp
  have hg : G.natDegree ≤ b := by
    unfold G
    refine (natDegree_sub_le _ _).trans (max_le ?_ hq.le)
    refine (natDegree_sub_le _ _).trans (max_le ?_ ?_)
    · simp
    · exact (degree_integral q).trans hq
  have lh (y : ℕ) (hy : y ∈ Ico a h) :
      (q * F).eval (y : ℚ) =
      q.eval (y : ℚ) * ∑ x ∈ Ico a h, if x < y then p.eval (x : ℚ) else 0 := by
    obtain ⟨hya, hyh⟩ := mem_Ico.mp hy
    have he : (Ico a h).filter (· < y) = Ico a y := by
      ext x
      simp only [mem_filter, mem_Ico]
      omega
    rw [eval_mul, ← sum_filter, he, sum_Ico_eq_sub _ hya]
    simp only [F, eval_sub, eval_C, eval_integral]
  have rh (x : ℕ) (hx : x ∈ Ico a h) :
      (p * G).eval (x : ℚ) =
      p.eval (x : ℚ) * ∑ y ∈ Ico a h, if x < y then q.eval (y : ℚ) else 0 := by
    obtain ⟨hxa, hxh⟩ := mem_Ico.mp hx
    have he : (Ico a h).filter (x < ·) = Ico (x+1) h := by
      ext y
      simp only [mem_filter, mem_Ico]
      omega
    rw [eval_mul, ← sum_filter, he, sum_Ico_eq_sub _ hxh, sum_range_succ]
    simp only [G, eval_sub, eval_C, eval_integral, sub_add_eq_sub_sub]
  calc
    _ = ∑ y ∈ Ico a h, w y * (q * F).eval (y : ℚ) := by
      refine sum_congr rfl fun y hy => ?_
      rw [lh y hy, mul_assoc]
    _ = c * ∑ y ∈ Ico a h, (q * F).eval (y : ℚ) :=
      prior _ (natDegree_mul_le.trans_lt (by omega))
    _ = c * ∑ x ∈ Ico a h, (p * G).eval (x : ℚ) := by
      apply congrArg (c * ·)
      calc
        _ = ∑ y ∈ Ico a h, ∑ x ∈ Ico a h,
            if x < y then p.eval (x : ℚ) * q.eval (y : ℚ) else 0 := by
          refine sum_congr rfl fun y hy => ?_
          rw [lh y hy, mul_sum]
          exact sum_congr rfl fun x _ => by simp [mul_ite, mul_comm]
        _ = _ := by
          rw [sum_comm]
          refine sum_congr rfl fun x hx => ?_
          rw [rh x hx, mul_sum]
          exact sum_congr rfl fun y _ => by simp [mul_ite]
    _ = ∑ x ∈ Ico a h, w x * (p * G).eval (x : ℚ) :=
      (prior _ (natDegree_mul_le.trans_lt (by omega))).symm
    _ = _ := by
      refine sum_congr rfl fun x hx => ?_
      rw [rh x hx, mul_assoc]

#print axioms sameGap
#print axioms support
#print axioms fit
#print axioms preserve

end RankSweep
