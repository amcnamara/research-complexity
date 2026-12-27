import Mathlib.Algebra.Order.BigOperators.Expect
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Three products sharing one target. All expectations in this file
are uniform on a nonempty finite set. Independence is tested on arbitrary
functions of each pair, never on triples. -/

open Finset
open scoped BigOperators
namespace FourDirections
noncomputable section

variable {Ω : Type*} [Fintype Ω]

def avg (a : Ω → ℝ) : ℝ := 𝔼 i, a i

structure UnitFn (a : Ω → ℝ) : Prop where
  nn : ∀ i, 0 ≤ a i
  sq : (𝔼 i, (a i)^2) = 1

def Indep (a b : Ω → ℝ) : Prop :=
  ∀ p q : ℝ → ℝ, (𝔼 i, p (a i) * q (b i)) = (𝔼 i, p (a i)) * (𝔼 i, q (b i))

def err (a b g : Ω → ℝ) : ℝ := 𝔼 i, (g i - a i * b i)^2

variable {a b c g : Ω → ℝ}

lemma Indep.symm (h : Indep a b) : Indep b a := by
  intro p q
  simpa only [mul_comm] using h q p

lemma Indep.first (h : Indep a b) : (𝔼 i, a i * b i) = avg a * avg b :=
  h id id

lemma Indep.prod (h : Indep a b) (ha : UnitFn a) (hb : UnitFn b) :
    (𝔼 i, (a i * b i)^2) = 1 := by
  simp only [mul_pow]
  exact (h (fun z => z^2) (fun z => z^2)).trans (by rw [ha.sq, hb.sq, one_mul])

lemma variance [Nonempty Ω] (ha : UnitFn a) : (𝔼 i, (a i - avg a)^2) = 1 - (avg a)^2 := by
  simp only [sub_sq, expect_sub_distrib, expect_add_distrib, ← expect_mul,
    ← mul_expect, Fintype.expect_const, ha.sq]
  unfold avg
  ring

lemma diff (ha : UnitFn a) (hb : UnitFn b) (ab : Indep a b) :
    (𝔼 i, (a i - b i)^2) = 2*(1 - avg a * avg b) := by
  simp only [sub_sq, mul_assoc, expect_sub_distrib, expect_add_distrib,
    ← mul_expect, ha.sq, hb.sq, ab.first]
  ring

lemma shifted [Nonempty Ω] (ha : UnitFn a) (hb : UnitFn b) (ab : Indep a b) :
    (𝔼 i, (a i*b i - 1)^2) = (𝔼 i, (a i - b i)^2) := by
  rw [diff ha hb ab]
  simp only [sub_sq, mul_one, one_pow, expect_sub_distrib, expect_add_distrib,
    ← mul_expect, Fintype.expect_const, ab.prod ha hb, ab.first]
  ring

lemma small (ha : UnitFn a) (hb : UnitFn b) (ab : Indep a b)
    (h1 : avg a ≤ 4/5) (h2 : avg b ≤ 4/5) (cap : ∀ i, (g i)^2 ≤ 2) :
    1/144 ≤ err a b g := by
  let f := fun i => a i * b i
  have hsq : (𝔼 i, (f i)^2) = 1 := ab.prod ha hb
  have hi : (𝔼 i, g i * f i) ≤ (10/7) * (avg a * avg b) := by
    rw [← ab.first, mul_expect]
    apply expect_le_expect
    intro i _
    exact mul_le_mul_of_nonneg_right (by nlinarith [cap i]) (mul_nonneg (ha.nn i) (hb.nn i))
  have mb : avg a * avg b ≤ (4/5)*(4/5) := by
    exact mul_le_mul h1 h2 (expect_nonneg fun i _ => hb.nn i) (by norm_num)
  have hlow : 1/12 ≤ 𝔼 i, (f i - g i)*f i := by
    simp only [sub_mul, ← sq, expect_sub_distrib, hsq]
    linarith
  have cs := expect_mul_sq_le_sq_mul_sq univ (fun i => f i - g i) f
  simp only [hsq, mul_one] at cs
  change 1/144 ≤ 𝔼 i, (g i - f i)^2
  simp_rw [sub_sq_comm (g _) (f _)]
  nlinarith only [hlow, cs]

variable [Nonempty Ω]

/-- Centering all three factors uses no three-way independence. -/
lemma centered (ab : Indep a b) (ac : Indep a c) (bc : Indep b c) :
    (𝔼 i, (c i - avg c)*((a i - avg a)*(b i - avg b))) =
    (𝔼 i, c i*(a i*b i)) - avg c * (avg a * avg b) := by
  calc
    _ = 𝔼 i, (c i*(a i*b i) - avg c*(a i*b i)
          - (a i*c i)*avg b - (b i*c i)*avg a
          + (avg b*avg c)*a i + (avg a*avg c)*b i
          + (avg a*avg b)*c i - (avg a*avg b)*avg c) := by
      apply expect_congr rfl
      intro i _
      ring
    _ = _ := by
      simp only [expect_sub_distrib, expect_add_distrib, Fintype.expect_const,
        ← mul_expect, ← expect_mul, ab.first, ac.first, bc.first]
      unfold avg
      ring

lemma triple (ha : UnitFn a) (hb : UnitFn b) (hc : UnitFn c)
    (ab : Indep a b) (ac : Indep a c) (bc : Indep b c) (big : 4/5 ≤ avg c) :
    (𝔼 i, c i*(a i*b i)) - avg c * (avg a * avg b) ≤
    (3/5)*(1-avg a * avg b) := by
  have cs := expect_mul_sq_le_sq_mul_sq univ (fun i => c i - avg c)
    (fun i => (a i - avg a)*(b i - avg b))
  have factor := ab (fun x => (x - avg a)^2) (fun x => (x - avg b)^2)
  simp only [centered ab ac bc, mul_pow, factor, variance ha, variance hb, variance hc] at cs
  have nonneg : 0 ≤ 1 - (avg c)^2 := (variance hc) ▸ expect_nonneg (fun i _ => sq_nonneg _)
  have upper : 1 - (avg c)^2 ≤ (3/5)^2 := by nlinarith only [big]
  have dom : (1 - (avg a)^2)*(1 - (avg b)^2) ≤ (1-avg a * avg b)^2 := by
    nlinarith only [sq_nonneg (avg a - avg b)]
  have nn : 0 ≤ (𝔼 i, (a i - b i)^2) := expect_nonneg fun i _ => sq_nonneg _
  rw [diff ha hb ab] at nn
  have z := cs.trans ((mul_le_mul_of_nonneg_left dom nonneg).trans
    (mul_le_mul_of_nonneg_right upper (sq_nonneg _)))
  rw [← mul_pow] at z
  exact le_of_sq_le_sq z (by linarith only [nn])

/-- Positive lower weight on the difference of the other two factors. -/
lemma weighted (ha : UnitFn a) (hb : UnitFn b) (hc : UnitFn c)
    (ab : Indep a b) (ac : Indep a c) (bc : Indep b c) (big : 4/5 ≤ avg c) :
    (𝔼 i, (a i - b i)^2)/5 ≤ 𝔼 i, c i*(a i-b i)^2 := by
  have da : (𝔼 i, c i*(a i)^2) = avg c :=
    (ac.symm id (fun x => x^2)).trans (by rw [ha.sq, mul_one]; rfl)
  have db : (𝔼 i, c i*(b i)^2) = avg c :=
    (bc.symm id (fun x => x^2)).trans (by rw [hb.sq, mul_one]; rfl)
  have nn : 0 ≤ (𝔼 i, (a i - b i)^2) := expect_nonneg fun i _ => sq_nonneg _
  have pos := mul_le_mul_of_nonneg_right big nn
  rw [diff ha hb ab] at pos ⊢
  have ex : (𝔼 i, c i*(a i-b i)^2) =
      𝔼 i, (c i*(a i)^2 + c i*(b i)^2 - 2*(c i*(a i*b i))) := by
    apply expect_congr rfl
    intro i _
    ring
  rw [ex, expect_sub_distrib, expect_add_distrib, da, db, ← mul_expect]
  linarith only [triple ha hb hc ab ac bc big, pos]

lemma large (ha : UnitFn a) (hb : UnitFn b) (hc : UnitFn c)
    (ab : Indep a b) (ac : Indep a c) (bc : Indep b c) (big : 4/5 ≤ avg c) (g : Ω → ℝ) :
    (𝔼 i, (g i-1)^2) ≤ 51 * (err a b g + err a c g + err b c g) := by
  have cs := expect_mul_sq_le_sq_mul_sq univ (fun i => c i*(a i-b i)) (fun i => a i-b i)
  simp only [mul_assoc, ← sq] at cs
  have t : 0 ≤ (𝔼 i, (a i - b i)^2) := expect_nonneg fun i _ => sq_nonneg _
  have z := weighted ha hb hc ab ac bc big
  have step : (𝔼 i, (a i-b i)^2) ≤ 25 * 𝔼 i, (c i*(a i-b i))^2 := by
    rcases t.eq_or_lt with h|h
    · rw [← h]
      positivity
    apply le_of_mul_le_mul_right _ h
    nlinarith only [cs, z, t]
  have hi : (𝔼 i, (c i*(a i-b i))^2) ≤ 2*(err a c g + err b c g) := by
    unfold err
    rw [mul_add, mul_expect, mul_expect, ← expect_add_distrib]
    apply expect_le_expect
    intro i _
    nlinarith only [sq_nonneg ((g i-a i*c i) + (g i-b i*c i))]
  have comb : (𝔼 i, (g i-1)^2) ≤ 51 * (err a b g + (1/50)*(𝔼 i, (a i*b i-1)^2)) := by
    unfold err
    rw [mul_expect, ← expect_add_distrib, mul_expect]
    apply expect_le_expect
    intro i _
    linarith only [sq_nonneg (50*(g i-a i*b i)-(a i*b i-1))]
  rw [shifted ha hb ab] at comb
  linarith only [step, hi, comb]

omit [Nonempty Ω] in
lemma err_comm (a b g : Ω → ℝ) : err a b g = err b a g := by
  unfold err
  simp only [mul_comm]

/-- The simultaneous estimate (2), with pointwise cap squared at two. -/
theorem three_products (ha : UnitFn a) (hb : UnitFn b) (hc : UnitFn c)
    (ab : Indep a b) (ac : Indep a c) (bc : Indep b c)
    (gn : ∀ i, 0 ≤ g i) (cap : ∀ i, (g i)^2 ≤ 2) :
    (𝔼 i, (g i-1)^2) ≤ 51 * (err a b g + err a c g + err b c g) := by
  by_cases cc : 4/5 ≤ avg c
  · exact large ha hb hc ab ac bc cc g
  by_cases bb : 4/5 ≤ avg b
  · have h := large ha hc hb ac ab bc.symm bb g
    rw [err_comm c b] at h
    linarith only [h]
  by_cases aa : 4/5 ≤ avg a
  · have h := large hb hc ha bc ab.symm ac.symm aa g
    rw [err_comm b a, err_comm c a] at h
    linarith only [h]
  have z : (𝔼 i, (g i-1)^2) ≤ 1 := by
    apply expect_le univ_nonempty
    intro i _
    nlinarith only [gn i, cap i, mul_nonneg (gn i) (show 0 ≤ 2 - g i by nlinarith [cap i])]
  have ua := le_of_not_ge aa
  have ub := le_of_not_ge bb
  have uc := le_of_not_ge cc
  linarith only [z, small ha hb ab ua ub cap, small ha hc ac ua uc cap,
    small hb hc bc ub uc cap]

/-- The same estimate written directly with the three pair correlations. -/
theorem three_correlations (ha : UnitFn a) (hb : UnitFn b) (hc : UnitFn c)
    (ab : Indep a b) (ac : Indep a c) (bc : Indep b c)
    (gn : ∀ i, 0 ≤ g i) (cap : ∀ i, (g i)^2 ≤ 2) :
    ((𝔼 i, g i*(a i*b i)) + (𝔼 i, g i*(a i*c i)) + (𝔼 i, g i*(b i*c i)))/3 ≤
    (1 + (𝔼 i, (g i)^2))/2 - (𝔼 i, (g i-1)^2)/306 := by
  have fact := three_products ha hb hc ab ac bc gn cap
  unfold err at fact
  have expand : ∀ f : Ω → ℝ, (𝔼 i, (g i - f i)^2) =
      (𝔼 i, (g i)^2) - 2*(𝔼 i, g i*f i) + (𝔼 i, (f i)^2) := by
    intro f
    simp only [sub_sq, mul_assoc, expect_add_distrib, expect_sub_distrib, ← mul_expect]
  rw [expand (fun i => a i*b i), expand (fun i => a i*c i), expand (fun i => b i*c i),
    ab.prod ha hb, ac.prod ha hc, bc.prod hb hc] at fact
  linarith only [fact]

#print axioms small
#print axioms centered
#print axioms triple
#print axioms weighted
#print axioms large
#print axioms three_products
#print axioms three_correlations
end
end FourDirections
