import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Data.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Powerset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

open Finset
noncomputable section
namespace MovementCheck

variable {I G : Type} [DecidableEq I] [AddCommGroup G] [DecidableEq G]
variable (a : I → G)

def support (R : Finset I) : Finset G := R.powerset.image (fun T => ∑ i ∈ T, a i)

def prob (R : Finset I) (x : G) : ℝ :=
  (∑ T ∈ R.powerset, if (∑ i ∈ T, a i) = x then (1 : ℝ) else 0) / 2^R.card

omit [DecidableEq I] in
theorem outside (R : Finset I) (x : G) (h : x ∉ support a R) :
    prob a R x = 0 := by
  have zero (T) (ht : T ∈ R.powerset) : (∑ i ∈ T, a i) ≠ x :=
    fun eq => h (mem_image.mpr ⟨T, ht, eq⟩)
  unfold prob
  rw [sum_eq_zero (fun T ht => if_neg (zero T ht)), zero_div]

theorem retained (R : Finset I) (i : I) : support a R ⊆ support a (insert i R) := by
  intro x hx
  obtain ⟨T, ht, rfl⟩ := mem_image.mp hx
  exact mem_image.mpr ⟨T, mem_powerset.mpr ((mem_powerset.mp ht).trans (subset_insert _ _)), rfl⟩

theorem shifted (R : Finset I) (i : I) (hi : i ∉ R) {x : G}
    (hx : x ∈ support a R) : x+a i ∈ support a (insert i R) := by
  obtain ⟨T, ht, rfl⟩ := mem_image.mp hx
  have fresh : i ∉ T := fun h => hi (mem_powerset.mp ht h)
  exact mem_image.mpr ⟨insert i T, mem_powerset.mpr (insert_subset_insert i (mem_powerset.mp ht)),
    by rw [sum_insert fresh, add_comm]⟩

/-- Fair inclusion at a new position, with the multiplicity of each value retained. -/
theorem average (R : Finset I) (i : I) (hi : i ∉ R) (x : G) :
    prob a (insert i R) x = (prob a R x + prob a R (x-a i))/2 := by
  have fresh (T) (ht : T ∈ R.powerset) : i ∉ T := fun h => hi (mem_powerset.mp ht h)
  have dis : Disjoint R.powerset (R.powerset.image (insert i)) := by
    apply disjoint_left.mpr
    intro T ht he
    obtain ⟨U, _, rfl⟩ := mem_image.mp he
    exact fresh _ ht (mem_insert_self _ _)
  have inj (T) (ht : T ∈ R.powerset) (U) (hu : U ∈ R.powerset)
      (eq : insert i T = insert i U) : T = U := by
    simpa only [erase_insert (fresh T ht), erase_insert (fresh U hu)] using
      congrArg (fun S : Finset I => S.erase i) eq
  have step : (∑ T ∈ R.powerset, if (∑ j ∈ insert i T, a j) = x then (1 : ℝ) else 0) =
      ∑ T ∈ R.powerset, if (∑ j ∈ T, a j) = x-a i then (1 : ℝ) else 0 := by
    refine sum_congr rfl fun T ht => ?_
    rw [sum_insert (fresh T ht), add_comm]
    simp only [eq_sub_iff_add_eq]
  unfold prob
  rw [powerset_insert, sum_union dis, sum_image inj, step, card_insert_of_not_mem hi,
    pow_succ, ← add_div, div_div]

variable (U : Finset I) (δ : ℝ)

def blocked (R : Finset I) (x : G) : Finset I :=
  (U \ R).filter (fun i => x+a i ∉ support a R)

def mass (R : Finset I) (x : G) : ℝ :=
  if δ * U.card ≤ ((blocked a U R x).card : ℝ) then prob a R x else 0

def energy (R : Finset I) := ∑ x ∈ support a R, mass a U δ R x ^ 2

theorem absent (R : Finset I) (x : G) (h : x ∉ support a R) :
    mass a U δ R x = 0 := by simp [mass, outside a R x h]

/-- A blocked child has the same outside index blocked at either parent. -/
theorem nested (R : Finset I) (i : I) (hi : i ∉ R) (x : G) :
    blocked a U (insert i R) x ⊆ blocked a U R x ∧
    blocked a U (insert i R) x ⊆ blocked a U R (x-a i) := by
  have old (j) (hj : j ∈ blocked a U (insert i R) x) : j ∈ U \ R := by
    obtain ⟨hu, hn⟩ := mem_sdiff.mp (mem_filter.mp hj).1
    exact mem_sdiff.mpr ⟨hu, fun h => hn (mem_insert_of_mem h)⟩
  constructor
  · intro j hj
    exact mem_filter.mpr ⟨old j hj, fun h => (mem_filter.mp hj).2 (retained a R i h)⟩
  · intro j hj
    refine mem_filter.mpr ⟨old j hj, ?_⟩
    intro hx
    have he : x-a i+a j+a i = x+a j := by rw [add_right_comm, sub_add_cancel]
    exact (mem_filter.mp hj).2 (he ▸ shifted a R i hi hx)

def part (R : Finset I) (i : I) (y : G) : ℝ :=
  mass a U δ R y ^ 2 / 2 -
    if y+a i ∉ support a R then mass a U δ R y ^ 2 / 4 else 0

/-- At an absent translate only one half-mass enters, so its square is
a quarter of the old square. Otherwise convexity suffices. -/
theorem pointwise (R : Finset I) (i : I) (hi : i ∉ R) (x : G) :
    mass a U δ (insert i R) x ^ 2 ≤
      mass a U δ R x ^ 2 / 2 + part a U δ R i (x-a i) := by
  by_cases big : δ * U.card ≤ ((blocked a U (insert i R) x).card : ℝ)
  · obtain ⟨s, t⟩ := nested a U R i hi x
    have h := big.trans (Nat.cast_le.mpr (card_le_card s))
    have h' := big.trans (Nat.cast_le.mpr (card_le_card t))
    simp only [part, mass, if_pos big, if_pos h, if_pos h', sub_add_cancel, average a R i hi]
    by_cases hz : x ∈ support a R
    · rw [if_neg (not_not.mpr hz)]
      nlinarith [sq_nonneg (prob a R x - prob a R (x-a i))]
    · rw [if_pos hz, outside a R x hz]
      apply le_of_eq
      ring
  · have zero : mass a U δ (insert i R) x = 0 := if_neg big
    rw [zero]
    unfold part
    split <;> nlinarith [sq_nonneg (mass a U δ R x), sq_nonneg (mass a U δ R (x-a i))]

theorem oneIndex (R : Finset I) (i : I) (hi : i ∉ R) :
    energy a U δ (insert i R) ≤ ∑ y ∈ support a R,
      (mass a U δ R y ^ 2 - if y+a i ∉ support a R then mass a U δ R y ^ 2 / 4 else 0) := by
  have left : (∑ x ∈ support a (insert i R), mass a U δ R x ^ 2 / 2) =
      ∑ x ∈ support a R, mass a U δ R x ^ 2 / 2 := by
    exact (sum_subset (retained a R i) (fun x _ hx => by simp [absent a U δ R x hx])).symm
  have right : (∑ x ∈ support a (insert i R), part a U δ R i (x-a i)) =
      ∑ y ∈ support a R, part a U δ R i y := by
    let V := (support a R).image (fun y => y+a i)
    have sub : V ⊆ support a (insert i R) := by
      intro x hx
      obtain ⟨y, hy, rfl⟩ := mem_image.mp hx
      exact shifted a R i hi hy
    have vanish (x) (_ : x ∈ support a (insert i R)) (hx : x ∉ V) :
        part a U δ R i (x-a i) = 0 := by
      have h : x-a i ∉ support a R :=
        fun h => hx (mem_image.mpr ⟨x-a i, h, sub_add_cancel _ _⟩)
      simp [part, absent a U δ R _ h]
    rw [← sum_subset sub vanish]
    unfold V
    rw [sum_image (fun _ _ _ _ h => add_right_cancel h)]
    simp
  unfold energy
  refine (sum_le_sum (s := support a (insert i R))
    (fun x _ => pointwise a U δ R i hi x)).trans ?_
  rw [sum_add_distrib, left, right, ← sum_add_distrib]
  refine sum_le_sum fun y _ => ?_
  unfold part
  linarith

/-- Sum over the remaining labelled positions, including repeated labels. -/
theorem contraction (hd : 0 ≤ δ) (R : Finset I) :
    (∑ i ∈ U \ R, energy a U δ (insert i R)) ≤
      ((U \ R).card : ℝ)*(1-δ/4)*energy a U δ R := by
  refine (sum_le_sum (s := U \ R)
    (fun i hi => oneIndex a U δ R i (mem_sdiff.mp hi).2)).trans ?_
  rw [sum_comm, energy, mul_sum]
  refine sum_le_sum fun y _ => ?_
  rw [sum_sub_distrib, sum_const, nsmul_eq_mul, ← sum_filter, sum_const, nsmul_eq_mul]
  by_cases big : δ * U.card ≤ ((blocked a U R y).card : ℝ)
  · have bound : δ * ((U \ R).card : ℝ) ≤ ((blocked a U R y).card : ℝ) :=
      (mul_le_mul_of_nonneg_left (Nat.cast_le.mpr
        (card_le_card (sdiff_subset : U \ R ⊆ U))) hd).trans big
    unfold blocked at bound
    linarith [mul_le_mul_of_nonneg_right bound (sq_nonneg (mass a U δ R y))]
  · have zero : mass a U δ R y = 0 := if_neg big
    simp [zero]

/-- Double count pairs (set, next position). Removing the distinguished
position is inverse to adjoining it. -/
theorem incidence (n : ℕ) (f : Finset I → ℝ) :
    (∑ R ∈ U.powersetCard n, ∑ i ∈ U \ R, f (insert i R)) =
      (↑n+1 : ℝ) * ∑ S ∈ U.powersetCard (n+1), f S := by
  let F := (U.powersetCard n).sigma (fun R => U \ R)
  let H := (U.powersetCard (n+1)).sigma (fun S => S)
  have forward (x : (Σ _ : Finset I, I)) (hx : x ∈ F) :
      (⟨insert x.2 x.1, x.2⟩ : Σ _ : Finset I, I) ∈ H := by
    obtain ⟨h1, h2⟩ := mem_sigma.mp hx
    obtain ⟨hs, hn⟩ := mem_powersetCard.mp h1
    obtain ⟨hu, hi⟩ := mem_sdiff.mp h2
    exact mem_sigma.mpr ⟨mem_powersetCard.mpr ⟨insert_subset hu hs,
      by rw [card_insert_of_not_mem hi, hn]⟩, mem_insert_self _ _⟩
  have backward (x : (Σ _ : Finset I, I)) (hx : x ∈ H) :
      (⟨x.1.erase x.2, x.2⟩ : Σ _ : Finset I, I) ∈ F := by
    obtain ⟨h1, h2⟩ := mem_sigma.mp hx
    obtain ⟨hs, hn⟩ := mem_powersetCard.mp h1
    exact mem_sigma.mpr ⟨mem_powersetCard.mpr ⟨(erase_subset _ _).trans hs,
      by rw [card_erase_of_mem h2, hn, Nat.add_sub_cancel]⟩,
      mem_sdiff.mpr ⟨hs h2, not_mem_erase _ _⟩⟩
  calc
    _ = ∑ x ∈ F, f (insert x.2 x.1) := sum_sigma' _ _ _
    _ = ∑ x ∈ H, f x.1 := by
      refine sum_bij' (fun x _ => ⟨insert x.2 x.1, x.2⟩) (fun x _ => ⟨x.1.erase x.2, x.2⟩)
        forward backward ?_ ?_ (fun _ _ => rfl)
      · rintro ⟨R,i⟩ h
        simp only [erase_insert (mem_sdiff.mp (mem_sigma.mp h).2).2]
      · rintro ⟨S,i⟩ h
        simp only [insert_erase (mem_sigma.mp h).2]
    _ = _ := by
      unfold H
      rw [sum_sigma, mul_sum]
      refine sum_congr rfl fun S h => ?_
      simp [sum_const, (mem_powersetCard.mp h).2]

theorem total (hd : 0 ≤ δ) (hu : δ < 1) (n : ℕ) (hn : n ≤ U.card) :
    (∑ R ∈ U.powersetCard n, energy a U δ R) ≤
      (U.card.choose n : ℝ) * (1-δ/4)^n := by
  induction n with
  | zero =>
    simp [energy, support, mass, prob]
    split <;> norm_num
    exact (card_filter_le _ _).trans (card_singleton _).le
  | succ n ih =>
    have le : n ≤ U.card := by omega
    let c : ℝ := 1-δ/4
    let l : ℝ := ↑(U.card-n)
    have cpos : 0 ≤ c := by unfold c; linarith
    have lpos : 0 ≤ l := Nat.cast_nonneg _
    have one (R) (h : R ∈ U.powersetCard n) :
        (∑ i ∈ U \ R, energy a U δ (insert i R)) ≤ l*c*energy a U δ R := by
      obtain ⟨sub, size⟩ := mem_powersetCard.mp h
      have rem : (U \ R).card = U.card-n := by
        have h' := card_sdiff_add_card_eq_card sub
        omega
      exact (contraction a U δ hd R).trans (by rw [rem])
    have choose : (↑n+1 : ℝ) * U.card.choose (n+1) = l * U.card.choose n := by
      unfold l
      rw [mul_comm, mul_comm _ (↑(U.card.choose n) : ℝ)]
      exact_mod_cast Nat.choose_succ_right_eq U.card n
    apply le_of_mul_le_mul_left _ (by positivity : 0 < (↑n+1 : ℝ))
    rw [← incidence]
    refine (sum_le_sum one).trans ?_
    rw [← mul_sum]
    refine (mul_le_mul_of_nonneg_left (ih le) (mul_nonneg lpos cpos)).trans ?_
    rw [← mul_assoc (↑n+1 : ℝ), choose, pow_succ]
    unfold c
    exact le_of_eq (by ring)

/-- Recover the fair-subset frequency rather than a uniform choice among
distinct sums. -/
theorem frequency (R : Finset I) :
    (∑ x ∈ support a R, mass a U δ R x) =
      ((R.powerset.filter (fun T => δ * U.card ≤
        ((blocked a U R (∑ i ∈ T, a i)).card : ℝ))).card : ℝ) / 2^R.card := by
  let test (x : G) : ℝ := if δ * U.card ≤ ((blocked a U R x).card : ℝ) then 1 else 0
  have one (x) : mass a U δ R x =
      (∑ T ∈ R.powerset, if (∑ i ∈ T, a i) = x then test x else 0) * (2^R.card : ℝ)⁻¹ := by
    unfold mass prob test
    split
    · next h => simp only [if_pos h, div_eq_mul_inv]
    · next h => simp [h]
  simp_rw [one]
  rw [← sum_mul, sum_comm, div_eq_mul_inv]
  congr 1
  calc
    _ = ∑ T ∈ R.powerset, test (∑ i ∈ T, a i) := by
      refine sum_congr rfl fun T ht => ?_
      rw [sum_ite_eq, if_pos (show (∑ i ∈ T, a i) ∈ support a R from
        mem_image.mpr ⟨T, ht, rfl⟩)]
    _ = _ := by simp [test]

def chance (n : ℕ) : ℝ :=
  (∑ R ∈ U.powersetCard n,
    ((R.powerset.filter (fun T => δ * U.card ≤
      ((blocked a U R (∑ i ∈ T, a i)).card : ℝ))).card : ℝ) / 2^R.card) /
    U.card.choose n

lemma squares {J : Type} (S : Finset J) (f : J → ℝ) :
    (∑ j ∈ S, f j)^2 ≤ (S.card : ℝ)*∑ j ∈ S, (f j)^2 := by
  simpa using sum_mul_sq_le_sq_mul_sq S (fun _ => (1 : ℝ)) f

/-- The support hypothesis is used at size n alone. -/
theorem bound (hd : 0 < δ) (hu : δ < 1) (n : ℕ) (hn : n ≤ U.card)
    (M : ℝ) (hm : 1 ≤ M)
    (size : ∀ R ∈ U.powersetCard n, ((support a R).card : ℝ) ≤ M) :
    chance a U δ n ≤ Real.sqrt (M * (1-δ/4)^n) := by
  let f (R : Finset I) := ∑ x ∈ support a R, mass a U δ R x
  let D := (U.card.choose n : ℝ)
  have pos : 0 < D := Nat.cast_pos.mpr (Nat.choose_pos hn)
  have one (R) (hr : R ∈ U.powersetCard n) : (f R)^2 ≤ M * energy a U δ R := by
    refine (squares (support a R) (mass a U δ R)).trans ?_
    exact mul_le_mul_of_nonneg_right (size R hr) (sum_nonneg (fun _ _ => sq_nonneg _))
  have sum := sum_le_sum one
  rw [← mul_sum] at sum
  have av := sum.trans (mul_le_mul_of_nonneg_left (total a U δ hd.le hu n hn)
    (show 0 ≤ M by linarith))
  have cs := squares (U.powersetCard n) f
  rw [card_powersetCard] at cs
  have both := cs.trans (mul_le_mul_of_nonneg_left av pos.le)
  apply Real.le_sqrt_of_sq_le
  unfold chance
  simp_rw [← frequency]
  change ((∑ R ∈ U.powersetCard n, f R)/D)^2 ≤ _
  rw [div_pow, div_le_iff₀ (pow_pos pos 2)]
  exact both.trans (le_of_eq (by unfold D; ring))

theorem exponential (hd : 0 < δ) (hu : δ < 1) (n : ℕ) (hn : n ≤ U.card)
    (M : ℝ) (hm : 1 ≤ M)
    (size : ∀ R ∈ U.powersetCard n, ((support a R).card : ℝ) ≤ M)
    (budget : Real.log M / Real.log 2 ≤ δ * n / 16) :
    chance a U δ n ≤ Real.exp (-δ * n / 16) := by
  have two : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have twoLe : Real.log 2 ≤ 1 := by
    linarith [Real.log_le_sub_one_of_pos (by norm_num : (0 : ℝ) < 2)]
  have nonneg : 0 ≤ δ * (n : ℝ) := mul_nonneg hd.le (Nat.cast_nonneg n)
  have lm : Real.log M ≤ δ * n / 16 :=
    ((div_le_iff₀ two).mp budget).trans
      (mul_le_of_le_one_right (by linarith) twoLe)
  have pos : 0 < 1-δ/4 := by linarith
  have lose := mul_le_mul_of_nonneg_left (Real.log_le_sub_one_of_pos pos)
    (Nat.cast_nonneg n : (0 : ℝ) ≤ n)
  refine (bound a U δ hd hu n hn M hm size).trans ?_
  rw [Real.sqrt_le_iff]
  refine ⟨(Real.exp_pos _).le, ?_⟩
  calc
    _ = Real.exp (Real.log M + n * Real.log (1-δ/4)) := by
      rw [Real.exp_add, Real.exp_nat_mul, Real.exp_log (by linarith : 0 < M),
        Real.exp_log pos]
    _ ≤ _ := by rw [sq, ← Real.exp_add, Real.exp_le_exp]; linarith

#print axioms outside
#print axioms retained
#print axioms shifted
#print axioms average
#print axioms absent
#print axioms nested
#print axioms pointwise
#print axioms oneIndex
#print axioms contraction
#print axioms incidence
#print axioms total
#print axioms frequency
#print axioms squares
#print axioms bound
#print axioms exponential

end MovementCheck
