import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

namespace Incidence

/- Positions here are numbered after skipping uncounted indices.
   A gap of f among counted indices is at least f in the original list. -/
theorem floorGap (g : ℕ → ℤ) (f last : ℕ) (hf : 0 < f)
    (ordered : ∀ i j, i ≤ j → j ≤ last → g i ≤ g j)
    (jump : ∀ i j, i + f ≤ j → j ≤ last → g i < g j) :
    g 0 + ↑(last / f) ≤ g last := by
  have blocks (n : ℕ) (fit : n * f ≤ last) : g 0 + n ≤ g (n * f) := by
    induction n with
    | zero => simp
    | succ n ih =>
      rw [Nat.succ_mul] at fit ⊢
      have := ih (by omega)
      have := jump (n*f) (n*f+f) (by omega) fit
      omega
  have fits := Nat.div_mul_le_self last f
  have total := blocks (last / f) fits
  exact le_trans total (ordered _ last fits (by omega))

/- A fixed template has trial error p. Count the probability of at least
   `a` failures given j so far and n independent draws still to make. -/
def tail (p : ℚ) (a : ℕ) : ℕ → ℕ → ℚ
  | 0, j => if a ≤ j then 1 else 0
  | n + 1, j => (1-p) * tail p a n j + p * tail p a n (j+1)

theorem moment (p : ℚ) (hp : 0 ≤ p) (bound : p ≤ 5/12) (a n j : ℕ) :
    0 ≤ tail p a n j ∧
    (7/5 : ℚ)^a * tail p a n j ≤ (7/5 : ℚ)^j * (7/6 : ℚ)^n := by
  induction n generalizing j with
  | zero =>
    by_cases h : a ≤ j
    · simpa [tail, h] using pow_le_pow_right₀ (by norm_num : (1:ℚ) ≤ 7/5) h
    · simp only [tail, if_neg h, mul_zero, pow_zero, mul_one]
      exact ⟨le_rfl, by positivity⟩
  | succ n ih =>
    rw [tail]
    have h1 : 0 ≤ 1-p := by linarith
    obtain ⟨hj, mj⟩ := ih j
    obtain ⟨hn, mn⟩ := ih (j+1)
    refine ⟨add_nonneg (mul_nonneg h1 hj) (mul_nonneg hp hn), ?_⟩
    calc
      _ = (1-p)*((7/5)^a * tail p a n j) + p*((7/5)^a * tail p a n (j+1)) := by ring
      _ ≤ (1-p)*((7/5)^j * (7/6)^n) + p*((7/5)^(j+1) * (7/6)^n) :=
        add_le_add (mul_le_mul_of_nonneg_left mj h1) (mul_le_mul_of_nonneg_left mn hp)
      _ = (7/5)^j * (7/6)^n * (1 + 2*p/5) := by ring
      _ ≤ (7/5)^j * (7/6)^n * (7/6) := mul_le_mul_of_nonneg_left (by linarith) (by positivity)
      _ = _ := by ring

theorem amplify (p : ℚ) (hp : 0 ≤ p) (bound : p ≤ 5/12) (n : ℕ) :
    (tail p ((n+1)/2) n 0)^2 ≤ (35/36 : ℚ)^n := by
  let a := (n+1)/2
  obtain ⟨f0, fm⟩ := moment p hp bound a n 0
  rw [pow_zero, one_mul] at fm
  have ha : n ≤ a*2 := by unfold a; omega
  apply le_of_mul_le_mul_left _ (show (0:ℚ) < (7/5 : ℚ)^n by positivity)
  calc
    _ ≤ (7/5 : ℚ)^(a*2) * (tail p a n 0)^2 :=
      mul_le_mul_of_nonneg_right (pow_le_pow_right₀ (by norm_num) ha) (sq_nonneg _)
    _ = ((7/5 : ℚ)^a * tail p a n 0)^2 := by rw [pow_mul, mul_pow]
    _ ≤ ((7/6 : ℚ)^n)^2 := pow_le_pow_left₀ (mul_nonneg (by positivity) f0) fm _
    _ = _ := by rw [← pow_mul, Nat.mul_comm, pow_mul, ← mul_pow]; norm_num

/- A joint sample includes both labellings and a common reply. Its
   distribution may correlate the permutations and the draws. -/
theorem transport {ι : Type} (S : Finset ι) (μ : ι → ℚ)
    (nonneg : ∀ i, 0 ≤ μ i) (mass : ∑ i ∈ S, μ i = 1)
    (x y gx gy reply : ι → ℚ) (D gap err : ℚ) (span : 0 ≤ D)
    (upper : ∀ i, gx i ≤ x i) (lower : ∀ i, y i + gap ≤ gy i)
    (width : ∀ i, gy i - gx i ≤ D)
    (ex : (∑ i ∈ S, if reply i = gx i then 0 else μ i) ≤ err)
    (ey : (∑ i ∈ S, if reply i = gy i then 0 else μ i) ≤ err) :
    gap - 2*D*err ≤ ∑ i ∈ S, μ i * (x i - y i) := by
  have both := mul_le_mul_of_nonneg_right (add_le_add ex ey) span
  rw [← Finset.sum_add_distrib, Finset.sum_mul] at both
  have h : ∑ i ∈ S, μ i * (gap - (x i - y i)) ≤ (err + err)*D := by
    refine le_trans (Finset.sum_le_sum ?_) both
    intro i _
    have hn := nonneg i
    have hx := upper i
    have hy := lower i
    have hw := width i
    split_ifs <;> nlinarith
  simp only [mul_sub, Finset.sum_sub_distrib, ← Finset.sum_mul, mass, one_mul] at h ⊢
  linarith

#print axioms Incidence.floorGap
#print axioms Incidence.moment
#print axioms Incidence.amplify
#print axioms Incidence.transport
end Incidence
