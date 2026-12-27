import Mathlib.LinearAlgebra.Matrix.Nondegenerate
import Mathlib.Tactic.Linarith

/- A square minor with single and doubled incidence columns.
   The graph-to-grammar step and the choice of the minor are separate. -/

namespace BalancedWidth

open Matrix Finset

def Inc {n : ℕ} (v : Fin n → ℤ) : Prop :=
  (∀ i, |v i| ≤ 1) ∧ ∀ i j, i ≠ j → v i ≠ 0 → v j ≠ 0 → v i = -v j

lemma inc_minor {n : ℕ} (A : Matrix (Fin n) (Fin n) ℤ)
    (col : ∀ j, Inc fun i => A i j) : |A.det| ≤ 1 := by
  induction n with
  | zero => simp
  | succ n ih =>
    by_cases h : ∃ j i, ∀ k, k ≠ i → A k j = 0
    · obtain ⟨j, i, hi⟩ := h
      rw [det_succ_column A j, Fintype.sum_eq_single i (fun k hk => by simp [hi k hk])]
      have sub := ih (A.submatrix i.succAbove j.succAbove)
        (fun t => ⟨fun x => (col _).1 _,
          fun x y ne => (col _).2 _ _ (Fin.succAbove_right_injective.ne ne)⟩)
      rw [abs_mul, abs_mul, abs_pow, abs_neg, abs_one, one_pow, one_mul]
      exact (mul_le_mul ((col j).1 i) sub (abs_nonneg _) (by decide : (0 : ℤ) ≤ 1)).trans
        (by decide)
    · push_neg at h
      have vanished : (fun _ : Fin (n+1) => (1 : ℤ)) ᵥ* A = 0 := by
        funext j
        simp only [vecMul, dotProduct, one_mul, Pi.zero_apply]
        obtain ⟨x, _, hx⟩ := h j 0
        obtain ⟨y, ne, hy⟩ := h j x
        have opp : A y j = -A x j := (col j).2 y x ne hy hx
        rw [Fintype.sum_eq_add y x ne]
        · simp [opp]
        · intro z hz
          by_contra hn
          have h₁ : A z j = -A y j := (col j).2 z y hz.1 hn hy
          have h₂ : A z j = -A x j := (col j).2 z x hz.2 hn hx
          omega
      have hd : A.det = 0 := by
        by_contra hn
        have := congrFun (eq_zero_of_vecMul_eq_zero hn vanished) 0
        simp at this
      simp [hd]

theorem split_minor {n : ℕ} (A : Matrix (Fin n) (Fin n) ℤ) (paid : Finset (Fin n))
    (single : ∀ j ∉ paid, Inc fun i => A i j)
    (double : ∀ j ∈ paid, ∃ u v, Inc u ∧ Inc v ∧ (fun i => A i j) = u + v) :
    |A.det| ≤ (2 : ℤ) ^ paid.card := by
  induction paid using Finset.induction_on generalizing A with
  | empty =>
    simpa using inc_minor A (fun j => single j (by simp))
  | @insert j s hj ih =>
    obtain ⟨u, v, hu, hv, he⟩ := double j (by simp)
    have step (w : Fin n → ℤ) (hw : Inc w) :
        |(A.updateCol j w).det| ≤ (2 : ℤ) ^ s.card := by
      apply ih
      · intro l hl
        by_cases e : l = j
        · subst l
          simpa only [updateCol_self] using hw
        · simpa only [updateCol_ne e] using single l (by simp [e, hl])
      · intro l hl
        have e : l ≠ j := by rintro rfl; contradiction
        simpa only [updateCol_ne e] using double l (by simp [hl])
    have eq := det_updateCol_add A j u v
    rw [← he, updateCol_eq_self] at eq
    rw [eq, card_insert_of_not_mem hj, pow_succ]
    exact (abs_add_le _ _).trans (by linarith [step u hu, step v hv])

lemma expand {n : ℕ} (A : Matrix (Fin (n+1)) (Fin (n+1)) ℤ) (bound : ℤ)
    (step : ∀ j : Fin (n+1), |(A.submatrix Fin.succ j.succAbove).det| ≤ bound) :
    |A.det| ≤ (∑ j, |A 0 j|) * bound := by
  rw [det_succ_row_zero, sum_mul]
  refine (abs_sum_le_sum_abs _ _).trans (sum_le_sum fun j _ => ?_)
  rw [abs_mul, abs_mul, abs_pow, abs_neg, abs_one, one_pow, one_mul]
  exact mul_le_mul_of_nonneg_left (step j) (abs_nonneg _)

/-- A square matrix with two output rows and production-flow entries below.
    Both output rows may be dense. The bound only pays for their masses
    and for the binary production columns. -/
theorem two_outputs {n : ℕ} (A : Matrix (Fin (n+2)) (Fin (n+2)) ℤ)
    (paid : Finset (Fin (n+2)))
    (single : ∀ j ∉ paid, Inc fun i : Fin n => A i.succ.succ j)
    (double : ∀ j ∈ paid, ∃ u v, Inc u ∧ Inc v ∧
      (fun i : Fin n => A i.succ.succ j) = u + v) :
    |A.det| ≤ (∑ j, |A 0 j|) * ((∑ j, |A (Fin.succ 0) j|) * (2 : ℤ)^paid.card) := by
  apply expand
  intro x
  have rem : (∑ j, |A (Fin.succ 0) (x.succAbove j)|) ≤ ∑ j, |A (Fin.succ 0) j| := by
    rw [Fin.sum_univ_succAbove (fun j => |A (Fin.succ 0) j|) x]
    exact le_add_of_nonneg_left (abs_nonneg _)
  refine (expand _ _ ?_).trans (mul_le_mul_of_nonneg_right rem (by positivity))
  intro y
  let f : Fin n → Fin (n+2) := x.succAbove ∘ y.succAbove
  let s := univ.filter (fun j => f j ∈ paid)
  have hf : Function.Injective f :=
    Fin.succAbove_right_injective.comp Fin.succAbove_right_injective
  have card : s.card ≤ paid.card :=
    card_le_card_of_injOn f (fun _ h => (mem_filter.mp h).2) hf.injOn
  refine (split_minor _ s ?_ ?_).trans (pow_le_pow_right₀ (by decide) card)
  · intro j hj
    exact single (f j) (fun h => hj (mem_filter.mpr ⟨mem_univ _, h⟩))
  · intro j hj
    exact double (f j) (mem_filter.mp hj).2

/-- From the Cramer numerator and a count of mandatory silent productions
    to the cutoff. Use one for empty leaves, three for coloured nice terms.
    Selecting independent columns and forming the numerator are premises. -/
theorem cutoff {n q g b silent : ℕ} {length : ℤ}
    (A : Matrix (Fin (n+2)) (Fin (n+2)) ℤ) (paid : Finset (Fin (n+2)))
    (single : ∀ j ∉ paid, Inc fun i : Fin n => A i.succ.succ j)
    (double : ∀ j ∈ paid, ∃ u v, Inc u ∧ Inc v ∧
      (fun i : Fin n => A i.succ.succ j) = u + v)
    (massG : (∑ j, |A 0 j|) = ↑(g+1 : ℕ))
    (massB : (∑ j, |A (Fin.succ 0) j|) = ↑(b+1 : ℕ))
    (budget : (g+1) + (b+1) + paid.card + silent ≤ q+1)
    (cramer : length ≤ 2 * |A.det|) :
    length ≤ (2 : ℤ) ^ (q-silent) := by
  have h := two_outputs A paid single double
  rw [massG, massB] at h
  have grow (t : ℕ) : (↑(t+1 : ℕ) : ℤ) ≤ 2 ^ t := by
    exact_mod_cast (Nat.lt_two_pow_self (n := t))
  calc
    length ≤ 2 * (↑(g+1 : ℕ) * (↑(b+1 : ℕ) * (2 : ℤ)^paid.card)) :=
      cramer.trans (mul_le_mul_of_nonneg_left h (by decide))
    _ ≤ 2 * (2^g * (2^b * (2 : ℤ)^paid.card)) := by
      apply mul_le_mul_of_nonneg_left _ (by decide)
      exact mul_le_mul (grow g) (mul_le_mul_of_nonneg_right (grow b) (by positivity))
        (by positivity) (by positivity)
    _ = 2 ^ (1 + (g + (b + paid.card))) := by simp only [pow_add, pow_one]
    _ ≤ _ := pow_le_pow_right₀ (by decide) (by omega)

#print axioms two_outputs
#print axioms cutoff

end BalancedWidth
