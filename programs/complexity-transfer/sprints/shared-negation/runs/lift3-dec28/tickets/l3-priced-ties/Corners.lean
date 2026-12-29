import Mathlib.Tactic

namespace LiftThree.Guard.Corners

/-- Inserting the mark at an exact nullity can be tested by
    subtracting two cumulative counts. -/
theorem insertMark (n j : ℕ) (inside : Bool) :
    (if n ≤ j then (1 : ℤ) else 0) -
        (if n + inside.toNat ≤ j then (1 : ℤ) else 0) =
    (if n = j ∧ inside = true then (1 : ℤ) else 0) := by
  cases inside <;> simp
  split_ifs <;> omega

/-- The conditional comparison of a constrained list with the
    independent-list model, after the basis of the list is fixed. -/
theorem globalRankCost (selected total sep : ℕ) (mass : ℝ)
    (hs : selected ≤ total) (hm : 0 ≤ mass)
    (paid : mass * 2^sep ≤ 2^selected) :
    0 ≤ mass * (1/2^selected - 1/2^total) ∧
    mass * (1/2^selected - 1/2^total) ≤ 1/2^sep := by
  have h : (1 : ℝ)/2^total ≤ 1/2^selected :=
    one_div_le_one_div_of_le (by positivity) (pow_le_pow_right₀ (by norm_num) hs)
  refine ⟨mul_nonneg hm (sub_nonneg.mpr h), ?_⟩
  calc
    _ ≤ mass * (1 / 2^selected) := mul_le_mul_of_nonneg_left (sub_le_self _ (by positivity)) hm
    _ = mass / 2^selected := by ring
    _ ≤ _ := (div_le_div_iff₀ (by positivity) (by positivity)).mpr (by simpa using paid)

/-- Expansion in errors gives a majorant without dividing by a
    possibly vanishing factor of the exact test. -/
theorem expand {α : Type} (s : Finset α) (x y z : α → ℝ)
    (hx : ∀ i, |x i| ≤ 1) (hy : ∀ i, |y i - x i| ≤ z i) :
    |(∏ i ∈ s, y i) - ∏ i ∈ s, x i| ≤ (∏ i ∈ s, (1 + z i)) - 1 := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert a s ha ih =>
    have hz : 0 ≤ z a := (abs_nonneg _).trans (hy a)
    have hya : |y a| ≤ 1 + z a := by
      calc
        _ = |x a + (y a - x a)| := by ring_nf
        _ ≤ _ := (abs_add_le _ _).trans (add_le_add (hx a) (hy a))
    have hp : |∏ i ∈ s, x i| ≤ 1 := by
      rw [Finset.abs_prod]
      exact Finset.prod_le_one (fun i _ => abs_nonneg _) (fun i _ => hx i)
    simp only [Finset.prod_insert ha]
    rw [show y a * (∏ i ∈ s, y i) - x a * (∏ i ∈ s, x i) =
        y a * ((∏ i ∈ s, y i) - ∏ i ∈ s, x i) + (y a - x a) * (∏ i ∈ s, x i) by ring]
    apply (abs_add_le _ _).trans
    rw [abs_mul, abs_mul]
    apply (add_le_add (mul_le_mul hya ih (abs_nonneg _) (by linarith))
      (mul_le_mul (hy a) hp (abs_nonneg _) hz)).trans
    exact le_of_eq (by ring)

/-- One normalized real Cauchy step on a conditional probability space.
    The inner function represents the mean over a fresh block. -/
theorem duplicate {ι : Type} (D : Finset ι) (p f a : ι → ℝ)
    (nonneg : ∀ i ∈ D, 0 ≤ p i) (unit : ∑ i ∈ D, p i = 1)
    (bound : ∀ i ∈ D, (a i)^2 ≤ 1) :
    (∑ i ∈ D, p i * (a i * f i))^2 ≤ ∑ i ∈ D, p i * (f i)^2 := by
  let v := ∑ i ∈ D, p i * (a i * f i)
  have h : ∀ i ∈ D, p i * (2 * v * (a i * f i) - v^2) ≤ p i * (f i)^2 := by
    intro i hi
    apply mul_le_mul_of_nonneg_left _ (nonneg i hi)
    nlinarith [sq_nonneg (a i * f i - v),
      mul_le_mul_of_nonneg_right (bound i hi) (sq_nonneg (f i))]
  have hs := Finset.sum_le_sum h
  simp only [mul_sub, Finset.sum_sub_distrib, ← Finset.sum_mul, unit, one_mul,
    mul_left_comm (p _) (2*v), ← Finset.mul_sum] at hs
  change 2*v*v - v^2 ≤ _ at hs
  change v^2 ≤ _
  linarith

#print axioms insertMark
#print axioms globalRankCost
#print axioms expand
#print axioms duplicate

end LiftThree.Guard.Corners
