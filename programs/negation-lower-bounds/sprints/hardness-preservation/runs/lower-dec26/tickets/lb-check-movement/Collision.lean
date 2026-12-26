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

#print axioms outside
#print axioms retained
#print axioms shifted
#print axioms average
#print axioms absent
#print axioms nested
#print axioms pointwise
#print axioms oneIndex
#print axioms contraction

end MovementCheck
