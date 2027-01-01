import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! A product inequality for finitely many independent Bernoulli choices.
The inputs of an event may overlap those of other events. At most three
of the event functions are allowed to depend on any one entry. -/
namespace MixtureReadThree
open Finset

theorem cubes {a b c : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) :
    0 ≤ a^3 + b^3 + c^3 - 3*a*b*c := by
  rw [show a^3+b^3+c^3-3*a*b*c = (a+b+c)*((a-b)^2+(b-c)^2+(c-a)^2)/2 by ring]
  positivity

theorem three {p q a b c x y z : ℝ} (hp : 0 ≤ p) (hq : 0 ≤ q)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c)
    (hx : 0 ≤ x) (hy : 0 ≤ y) (hz : 0 ≤ z) :
    (p*(a*b*c)+q*(x*y*z))^3 ≤
      (p*a^3+q*x^3)*(p*b^3+q*y^3)*(p*c^3+q*z^3) := by
  have h₁ := mul_nonneg (mul_nonneg (sq_nonneg p) hq)
    (cubes (a := a*b*z) (b := a*y*c) (c := x*b*c)
      (by positivity) (by positivity) (by positivity))
  have h₂ := mul_nonneg (mul_nonneg hp (sq_nonneg q))
    (cubes (a := a*y*z) (b := x*b*z) (c := x*y*c)
      (by positivity) (by positivity) (by positivity))
  linarith only [h₁, h₂]

variable {I : Type*}

theorem small (S : Finset I) (a b : I → ℝ) {p q : ℝ}
    (hp : 0 ≤ p) (hq : 0 ≤ q) (sum : p+q = 1)
    (ha : ∀ i, 0 ≤ a i) (hb : ∀ i, 0 ≤ b i) (hs : S.card ≤ 3) :
    (p * ∏ i ∈ S, a i + q * ∏ i ∈ S, b i)^3 ≤
      ∏ i ∈ S, (p*(a i)^3 + q*(b i)^3) := by
  classical
  have h0 : S.card = 0 ∨ S.card = 1 ∨ S.card = 2 ∨ S.card = 3 := by omega
  rcases h0 with h|h|h|h
  · rw [card_eq_zero.mp h]
    simp [sum]
  · obtain ⟨i, rfl⟩ := card_eq_one.mp h
    simpa [sum] using three hp hq (ha i) (show (0:ℝ) ≤ 1 by norm_num)
      (show (0:ℝ) ≤ 1 by norm_num) (hb i)
      (show (0:ℝ) ≤ 1 by norm_num) (show (0:ℝ) ≤ 1 by norm_num)
  · obtain ⟨i,j,ne,rfl⟩ := card_eq_two.mp h
    simpa [ne, sum] using three hp hq (ha i) (ha j) (show (0:ℝ) ≤ 1 by norm_num)
      (hb i) (hb j) (show (0:ℝ) ≤ 1 by norm_num)
  · obtain ⟨i,j,k,ij,ik,jk,rfl⟩ := card_eq_three.mp h
    simpa [ij, ik, jk, mul_assoc] using three hp hq (ha i) (ha j) (ha k)
      (hb i) (hb j) (hb k)

variable [Fintype I] [DecidableEq I]

theorem one_bit (S : Finset I) (a b : I → ℝ) {p q : ℝ}
    (hp : 0 ≤ p) (hq : 0 ≤ q) (sum : p+q = 1)
    (ha : ∀ i, 0 ≤ a i) (hb : ∀ i, 0 ≤ b i) (hs : S.card ≤ 3)
    (same : ∀ i ∉ S, a i = b i) :
    (p * ∏ i, a i + q * ∏ i, b i)^3 ≤ ∏ i, (p*(a i)^3 + q*(b i)^3) := by
  let C := univ \ S
  have split (g : I → ℝ) : (∏ i, g i) = (∏ i ∈ S, g i) * ∏ i ∈ C, g i := by
    rw [mul_comm]
    exact (prod_sdiff (subset_univ S)).symm
  have hc : (∏ i ∈ C, b i) = ∏ i ∈ C, a i :=
    prod_congr rfl fun i hi => (same i (mem_sdiff.mp hi).2).symm
  have hu : (∏ i ∈ C, (p*(a i)^3 + q*(b i)^3)) = (∏ i ∈ C, a i)^3 := by
    rw [← prod_pow]
    apply prod_congr rfl
    intro i hi
    rw [← same i (mem_sdiff.mp hi).2, ← add_mul, sum, one_mul]
  rw [split a, split b, split (fun i => p*(a i)^3 + q*(b i)^3), hc, hu,
      ← mul_assoc, ← mul_assoc, ← add_mul, mul_pow]
  exact mul_le_mul_of_nonneg_right (small S a b hp hq sum ha hb hs)
    (pow_nonneg (prod_nonneg fun i _ => ha i) _)

variable {J : Type*} [DecidableEq J]
abbrev State (J : Type*) := J → Bool

noncomputable def step (p : ℝ) (j : J) (f : State J → ℝ) (x : State J) :=
  p*f (Function.update x j true) + (1-p)*f (Function.update x j false)

noncomputable def avg (p : ℝ) : List J → (State J → ℝ) → State J → ℝ
  | [], f, x => f x
  | j::l, f, x => avg p l (step p j f) x

variable {p : ℝ}

lemma avg_mono (hp : 0 ≤ p) (h1 : p ≤ 1) (l : List J) (x : State J)
    {f g : State J → ℝ} (h : ∀ y, f y ≤ g y) :
    avg p l f x ≤ avg p l g x := by
  induction l generalizing f g with
  | nil => exact h x
  | cons j l ih =>
    apply ih (f := step p j f) (g := step p j g)
    intro y
    exact add_le_add (mul_le_mul_of_nonneg_left (h _) hp)
      (mul_le_mul_of_nonneg_left (h _) (sub_nonneg.mpr h1))

lemma avg_nn (hp : 0 ≤ p) (h1 : p ≤ 1) (l : List J) (x : State J)
    {f : State J → ℝ} (h : ∀ y, 0 ≤ f y) : 0 ≤ avg p l f x := by
  induction l generalizing f with
  | nil => exact h x
  | cons j l ih =>
    apply ih (f := step p j f)
    intro y
    exact add_nonneg (mul_nonneg hp (h _)) (mul_nonneg (sub_nonneg.mpr h1) (h _))

def Reads (S : J → Finset I) (f : I → State J → ℝ) :=
  ∀ (j : J) (i : I), i ∉ S j → ∀ (x y : State J), (∀ k, k ≠ j → x k = y k) → f i x = f i y

/-- Cubing removes all fractional powers from the read-three conclusion.
The list with each entry once gives the joint Bernoulli product measure. -/
theorem product_bound (hp : 0 ≤ p) (h1 : p ≤ 1)
    (l : List J) (start : State J)
    (S : J → Finset I) (hs : ∀ j, (S j).card ≤ 3)
    (f : I → State J → ℝ) (hf : ∀ i x, 0 ≤ f i x) (uses : Reads S f) :
    (avg p l (fun x => ∏ i, f i x) start)^3 ≤
    ∏ i, avg p l (fun x => (f i x)^3) start := by
  induction l generalizing f with
  | nil =>
    simp only [avg, prod_pow, le_refl]
  | cons j l ih =>
    let F : I → State J → ℝ := fun i => step p j (fun y => (f i y)^3)
    have nn (i : I) (x : State J) : 0 ≤ F i x :=
      add_nonneg (mul_nonneg hp (pow_nonneg (hf i _) _))
        (mul_nonneg (sub_nonneg.mpr h1) (pow_nonneg (hf i _) _))
    let g : I → State J → ℝ := fun i x => (F i x)^((3:ℝ)⁻¹)
    have gn (i : I) (x : State J) : 0 ≤ g i x := Real.rpow_nonneg (nn i x) _
    have cube (i : I) (x : State J) : (g i x)^3 = F i x := by
      exact Real.rpow_inv_natCast_pow (n := 3) (nn i x) (by decide)
    have gu : Reads S g := by
      intro k i hi x y eq
      have same (b : Bool) :
          f i (Function.update x j b) = f i (Function.update y j b) := by
        apply uses k i hi
        intro a ha
        simp only [Function.update_apply, eq a ha]
      simp only [g, F, step, same]
    have bound (x : State J) :
        step p j (fun y => ∏ i, f i y) x ≤ ∏ i, g i x := by
      apply le_of_pow_le_pow_left₀ (n := 3) (by decide) (prod_nonneg fun i _ => gn i x)
      rw [← prod_pow]
      simp_rw [cube]
      apply one_bit (S j) _ _ hp (sub_nonneg.mpr h1) (by ring)
        (fun i => hf i _) (fun i => hf i _) (hs j)
      intro i hi
      apply uses j i hi
      intro a ha
      simp [Function.update_apply, ha]
    have pos : 0 ≤ avg p l (step p j (fun y => ∏ i, f i y)) start := by
      apply avg_nn hp h1
      intro x
      exact add_nonneg (mul_nonneg hp (prod_nonneg fun i _ => hf i _))
        (mul_nonneg (sub_nonneg.mpr h1) (prod_nonneg fun i _ => hf i _))
    have h := (pow_le_pow_left₀ pos (avg_mono hp h1 l start bound) 3).trans (ih g gn gu)
    simp_rw [cube] at h
    exact h

/-- A matching of tests with arbitrary, possibly unequal,
    marginal probability bounds. -/
theorem all_events (hp : 0 ≤ p) (h1 : p ≤ 1)
    (l : List J) (start : State J) (S : J → Finset I) (hs : ∀ j, (S j).card ≤ 3)
    (f : I → State J → ℝ) (hf : ∀ i x, f i x = 0 ∨ f i x = 1) (uses : Reads S f)
    (b : I → ℝ) (bound : ∀ i, avg p l (f i) start ≤ b i) :
    (avg p l (fun x => ∏ i, f i x) start)^3 ≤ ∏ i, b i := by
  have nonneg (i : I) (x : State J) : 0 ≤ f i x := by
    rcases hf i x with h|h <;> simp [h]
  have cube (i : I) (x : State J) : f i x ^ 3 = f i x := by
    rcases hf i x with h|h <;> simp [h]
  have h := product_bound hp h1 l start S hs f nonneg uses
  simp_rw [cube] at h
  exact h.trans (prod_le_prod (fun i _ => avg_nn hp h1 l start (nonneg i)) (fun i _ => bound i))

section Matching

variable {A : Type*} [DecidableEq A]
abbrev Triple (A : Type*) := A × A × A

def shares (x y : Triple A) : Prop :=
  x.1 = y.1 ∨ x.2.1 = y.2.1 ∨ x.2.2 = y.2.2

instance (x y : Triple A) : Decidable (shares x y) := by unfold shares; infer_instance

/-- Specialization to the actual three positions. The test for a center
    only reads entries sharing at least one of those positions. -/
theorem matching (hp : 0 ≤ p) (h1 : p ≤ 1)
    (l : List (Triple A)) (start : State (Triple A)) (c : I → Triple A)
    (hc : ∀ i j, shares (c i) (c j) → i = j)
    (f : I → State (Triple A) → ℝ) (hf : ∀ i x, f i x = 0 ∨ f i x = 1)
    (locality : ∀ i x y, (∀ t, shares (c i) t → x t = y t) → f i x = f i y)
    (b : ℝ) (bound : ∀ i, avg p l (f i) start ≤ b) :
    (avg p l (fun x => ∏ i, f i x) start)^3 ≤ b^Fintype.card I := by
  let S := fun t => univ.filter (fun i => shares (c i) t)
  have single (g : Triple A → A) (h : ∀ x y, g x = g y → shares x y) (v : A) :
      (univ.filter (fun i => g (c i) = v)).card ≤ 1 := by
    apply card_le_one.mpr
    intro i hi j hj
    exact hc i j (h _ _ ((mem_filter.mp hi).2.trans (mem_filter.mp hj).2.symm))
  have hs (t : Triple A) : (S t).card ≤ 3 := by
    let X := univ.filter (fun i => (c i).1 = t.1)
    let Y := univ.filter (fun i => (c i).2.1 = t.2.1)
    let Z := univ.filter (fun i => (c i).2.2 = t.2.2)
    have cover : S t ⊆ X ∪ (Y ∪ Z) := by
      intro i hi
      simpa [S, X, Y, Z, shares] using hi
    have hx : X.card ≤ 1 := single (fun x => x.1) (fun _ _ h => .inl h) _
    have hy : Y.card ≤ 1 := single (fun x => x.2.1) (fun _ _ h => .inr (.inl h)) _
    have hz : Z.card ≤ 1 := single (fun x => x.2.2) (fun _ _ h => .inr (.inr h)) _
    have h₀ := (card_le_card cover).trans (card_union_le X (Y ∪ Z))
    have h₂ := card_union_le Y Z
    omega
  have reads : Reads S f := by
    intro t i hi x y he
    apply locality
    intro u hu
    apply he
    intro eq
    subst u
    exact hi (mem_filter.mpr ⟨mem_univ _, hu⟩)
  simpa using all_events hp h1 l start S hs f hf reads (fun _ => b) bound

end Matching

#print axioms one_bit
#print axioms product_bound
#print axioms all_events
#print axioms matching

end MixtureReadThree
