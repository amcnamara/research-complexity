import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/- A physical step index is distinct even if its projected edge occurs
many times. The statements below concern projections already chosen. -/
namespace ShortQuestions
open Finset

def Balanced (p : ℕ → ℕ) (steps : Finset ℕ) : Prop :=
  ∀ φ : ℕ → ℤ, (∑ i ∈ steps, (φ (p (i+1)) - φ (p i))) = 0

/-- A projected integer walk can backtrack, but increments by at most one. -/
theorem hit (p : ℕ → ℕ) (rise : ∀ i, p (i+1) ≤ p i + 1)
    (a b r : ℕ) (ab : a ≤ b) (lo : p a ≤ r) (hi : r < p b) :
    ∃ t ∈ Ico a b, p t = r ∧ p (t+1) = r+1 := by
  induction b with
  | zero =>
    have : a = 0 := by omega
    subst a
    omega
  | succ b ih =>
    have ne : a ≠ b+1 := by intro h; rw [h] at lo; omega
    by_cases z : p b ≤ r
    · have := rise b
      exact ⟨b, mem_Ico.mpr ⟨by omega, by omega⟩, by omega, by omega⟩
    · obtain ⟨t,h,f,g⟩ := ih (by omega) (by omega)
      rw [mem_Ico] at h
      exact ⟨t, mem_Ico.mpr ⟨h.1, by omega⟩, f, g⟩

/-- Keep one distinct forward edge per projected rank. The complement
has no net change under any integer potential. -/
theorem extract (p : ℕ → ℕ) (rise : ∀ i, p (i+1) ≤ p i + 1)
    (a b : ℕ) (ab : a ≤ b) (ends : p a ≤ p b) :
    ∃ pick : ℕ → ℕ,
      (∀ r ∈ Ico (p a) (p b), pick r ∈ Ico a b ∧
        p (pick r) = r ∧ p (pick r+1) = r+1) ∧
      Set.InjOn pick (Ico (p a) (p b) : Finset ℕ) ∧
      Balanced p (Ico a b \ (Ico (p a) (p b)).image pick) := by
  classical
  let R := Ico (p a) (p b)
  have ex : ∀ r, ∃ t, r ∈ R → t ∈ Ico a b ∧ p t = r ∧ p (t+1) = r+1 := by
    intro r
    by_cases hr : r ∈ R
    · obtain ⟨u,v⟩ := mem_Ico.mp hr
      obtain ⟨t,h⟩ := hit p rise a b r ab u v
      exact ⟨t, fun _ => h⟩
    · exact ⟨0, fun h => (hr h).elim⟩
  let pick r := Classical.choose (ex r)
  have hp : ∀ r ∈ R, pick r ∈ Ico a b ∧ p (pick r) = r ∧ p (pick r+1) = r+1 :=
    fun r => Classical.choose_spec (ex r)
  have inj : Set.InjOn pick R := by
    intro i hi j hj e
    exact (hp i hi).2.1.symm.trans ((congrArg p e).trans (hp j hj).2.1)
  have cover : R.image pick ⊆ Ico a b := by
    intro t ht
    obtain ⟨r, hr, rfl⟩ := mem_image.mp ht
    exact (hp r hr).1
  refine ⟨pick, hp, inj, ?_⟩
  intro φ
  let f i := φ (p (i+1)) - φ (p i)
  have whole : (∑ i ∈ Ico a b, f i) = φ (p b) - φ (p a) :=
    sum_Ico_sub (fun i => φ (p i)) ab
  have chosen : (∑ i ∈ R.image pick, f i) = φ (p b) - φ (p a) := by
    rw [sum_image inj]
    refine Eq.trans (sum_congr rfl ?_) (sum_Ico_sub φ ends)
    intro r hr
    simp only [f, (hp r hr).2.1, (hp r hr).2.2]
  have total := sum_sdiff cover (f := f)
  rw [whole, chosen] at total
  exact add_right_cancel (total.trans (zero_add _).symm)

theorem join {p : ℕ → ℕ} {l r : Finset ℕ}
    (left : Balanced p l) (right : Balanced p r) (dis : Disjoint l r) :
    Balanced p (l ∪ r) := by
  intro φ
  rw [sum_union dis, left φ, right φ, zero_add]

/-- h is horizontal flux on one projected horizontal edge at height y,
v is vertical flux at column x. The diagonal has already cancelled. -/
theorem product_zero (p q : ℕ → ℕ) (X Y : Finset ℕ)
    (bx : Balanced p X) (by' : Balanced q Y)
    (h v : ℕ → ℕ → ℕ → ℤ) :
    (∑ i ∈ X, ∑ j ∈ Y,
      ((h (p i) (p (i+1)) (q j) - h (p i) (p (i+1)) (q (j+1))) +
       (v (q j) (q (j+1)) (p (i+1)) - v (q j) (q (j+1)) (p i)))) = 0 := by
  simp only [sum_add_distrib]
  have horiz : (∑ i ∈ X, ∑ j ∈ Y,
      (h (p i) (p (i+1)) (q j) - h (p i) (p (i+1)) (q (j+1)))) = 0 := by
    refine sum_eq_zero fun i _ => ?_
    have z := by' (h (p i) (p (i+1)))
    rw [sum_sub_distrib] at z ⊢
    omega
  rw [horiz, zero_add, sum_comm]
  exact sum_eq_zero fun j _ => bx (v (q j) (q (j+1)))

/-- Correct faces lost to cancellation cost at most one per wrong face.
A wrong level forces a higher correct one even with overlapping classes.
Here Q is q^a and M is the maximum number of classes. -/
theorem growth (T e lost C M q Q : ℕ) (err : Q ≤ e)
    (rate : 2 * (M*q) * e ≤ T) (large : 2 ≤ M*q)
    (charge : lost ≤ e) (cover : T ≤ e + lost + M*C)
    (pos : 0 < M) :
    Q*q ≤ C := by
  have h1 : 2*e ≤ (M*q)*e := Nat.mul_le_mul_right e large
  have h2 : (M*q)*Q ≤ (M*q)*e := Nat.mul_le_mul_left _ err
  apply (Nat.le_of_mul_le_mul_left _ pos)
  nlinarith only [err, rate, charge, cover, h1, h2]

#print axioms hit
#print axioms extract
#print axioms join
#print axioms product_zero
#print axioms growth
end ShortQuestions
