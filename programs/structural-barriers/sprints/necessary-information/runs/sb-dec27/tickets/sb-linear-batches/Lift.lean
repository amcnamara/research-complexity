import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Moment comparison and simultaneous choice for the regular lift.
U indexes both core slots and core rows. Ω indexes equally likely lifts.
The joint avoidance assumption is for each support separately. -/
namespace LinearBatches
noncomputable section
open Finset Real

/-- Each factor of the exact without-replacement product is bounded by
the first one. a is the number of allowed images among N possibilities. -/
theorem without_replacement (N a b : ℕ) (hp : 0 < N) (ha : a ≤ N) (hb : b ≤ a) :
    (∏ i ∈ range b, ((a : ℝ) - i) / (N - i : ℝ)) ≤ ((a : ℝ) / N) ^ b := by
  have hn : (0 : ℝ) < N := by exact_mod_cast hp
  have h (i : ℕ) (hi : i ∈ range b) : (i : ℝ) < a := by
    exact_mod_cast (mem_range.mp hi).trans_le hb
  have le : (a : ℝ) ≤ N := by exact_mod_cast ha
  calc
    _ ≤ ∏ _i ∈ range b, (a : ℝ) / N := by
      apply prod_le_prod
      · intro i hi
        exact div_nonneg (sub_nonneg.mpr (h i hi).le)
          (sub_nonneg.mpr ((h i hi).le.trans le))
      · intro i hi
        rw [div_le_div_iff₀ (sub_pos.mpr ((h i hi).trans_le le)) hn]
        linarith only [mul_le_mul_of_nonneg_left le (Nat.cast_nonneg (α := ℝ) i)]
    _ = _ := by simp [div_pow]

variable {U Ω : Type*} [Fintype U]

/-- AM-GM at the cap of two, using the exponential tangent. -/
lemma product_cap (y : U → ℝ) (hn : ∀ j, 0 ≤ y j)
    (budget : ∑ j, y j ≤ Fintype.card U) :
    (∏ j, (1 + y j)) ≤ (2 : ℝ) ^ Fintype.card U := by
  let z := fun j => (y j - 1) / 2
  have hz : ∑ j, z j ≤ 0 := by
    unfold z
    simp only [div_eq_mul_inv, ← sum_mul, sum_sub_distrib, sum_const, card_univ, nsmul_eq_mul]
    linarith
  calc
    _ ≤ ∏ j, 2 * exp (z j) := by
      apply prod_le_prod
      · exact fun j _ => add_nonneg zero_le_one (hn j)
      · intro j _
        unfold z
        linarith only [add_one_le_exp ((y j - 1) / 2)]
    _ = 2 ^ Fintype.card U * exp (∑ j, z j) := by
      rw [prod_mul_distrib, prod_const, card_univ, exp_sum]
    _ ≤ _ := mul_le_of_le_one_right (by positivity) (exp_le_one_iff.mpr hz)

variable [DecidableEq U] [Fintype Ω]

def miss (S A : Finset U) : ℝ := if Disjoint S A then 1 else 0

def power (S : U → Finset U) (A : Finset U) (t : ℝ) :=
  (1 + t) ^ (univ.filter fun j => Disjoint (S j) A).card

lemma expand (S : U → Finset U) (A : Finset U) (t : ℝ) :
    power S A t = ∑ J ∈ (univ : Finset U).powerset, ∏ j ∈ J, t * miss (S j) A := by
  have term (j : U) : 1 + t * miss (S j) A =
      if Disjoint (S j) A then 1 + t else 1 := by
    unfold miss
    split <;> simp
  rw [← prod_one_add]
  simp only [term, prod_ite, prod_const, prod_const_one, mul_one, one_pow, power]

/-- Equation (5), with the denominators for uniform sampling cleared. -/
theorem moment (S : Ω → U → Finset U) (A : Finset U) (t : ℝ) (ht : 0 ≤ t)
    (p : U → ℝ) (hp : ∀ j, 0 ≤ p j) (budget : (∑ j, t * p j) ≤ Fintype.card U)
    (joint : ∀ J : Finset U, (∑ o, ∏ j ∈ J, miss (S o j) A) ≤
      Fintype.card Ω * (∏ j ∈ J, p j)) :
    (∑ o, power (S o) A t) ≤ Fintype.card Ω * (2 : ℝ) ^ Fintype.card U := by
  simp_rw [expand]
  rw [sum_comm]
  refine le_trans ?_ (mul_le_mul_of_nonneg_left
    (product_cap (fun j => t * p j) (fun j => mul_nonneg ht (hp j)) budget)
    (Nat.cast_nonneg (Fintype.card Ω)))
  rw [prod_one_add, mul_sum]
  apply sum_le_sum
  intro J _
  simp only [prod_mul_distrib, prod_const, ← mul_sum]
  rw [mul_left_comm (Fintype.card Ω : ℝ)]
  exact mul_le_mul_of_nonneg_left (joint J) (pow_nonneg ht _)

/-- The cost C can be correlated with all the powers. Here C counts cycles
and B is n^4. Fix a single lift before the adversary chooses A. -/
theorem simultaneous [Nonempty Ω] (S : Ω → U → Finset U)
    (t : Finset U → ℝ) (ht : ∀ A, 0 ≤ t A)
    (p : Finset U → U → ℝ) (hp : ∀ A j, 0 ≤ p A j)
    (budget : ∀ A, (∑ j, t A * p A j) ≤ Fintype.card U)
    (joint : ∀ A J : Finset U, (∑ o, ∏ j ∈ J, miss (S o j) A) ≤
      Fintype.card Ω * (∏ j ∈ J, p A j))
    (C : Ω → ℝ) (B : ℝ) (hc : ∀ o, 0 ≤ C o) (hb : 0 < B)
    (cycles : (∑ o, C o) ≤ Fintype.card Ω * B) :
    ∃ o, C o ≤ 2 * B ∧ ∀ A, power (S o) A (t A) ≤ 2 * 4 ^ Fintype.card U := by
  let P := fun o => ∑ A, power (S o) A (t A)
  let L := (4 : ℝ) ^ Fintype.card U
  have hl : 0 < L := by unfold L; positivity
  have nn (o : Ω) (A : Finset U) : 0 ≤ power (S o) A (t A) :=
    pow_nonneg (add_nonneg zero_le_one (ht A)) _
  have bound : ∑ o, P o ≤ Fintype.card Ω * L := by
    unfold P
    rw [sum_comm]
    calc
      _ ≤ ∑ _A : Finset U, Fintype.card Ω * (2 : ℝ) ^ Fintype.card U :=
        sum_le_sum fun A _ => moment S A _ (ht A) _ (hp A) (budget A) (joint A)
      _ = _ := by
        rw [sum_const, card_univ, Fintype.card_finset, nsmul_eq_mul, Nat.cast_pow,
          Nat.cast_ofNat, mul_left_comm, ← mul_pow]
        unfold L
        norm_num
  have both : ∑ o, (B * P o + L * C o) ≤ ∑ _o : Ω, 2 * B * L := by
    rw [sum_add_distrib, ← mul_sum, ← mul_sum, sum_const, card_univ, nsmul_eq_mul]
    linarith only [mul_le_mul_of_nonneg_left bound hb.le, mul_le_mul_of_nonneg_left cycles hl.le]
  obtain ⟨o, _, ho⟩ := exists_le_of_sum_le univ_nonempty both
  refine ⟨o, ?_, fun A => ?_⟩
  · have po : 0 ≤ P o := sum_nonneg fun A _ => nn o A
    apply le_of_mul_le_mul_left _ hl
    linarith only [ho, mul_nonneg hb.le po]
  · have small : power (S o) A (t A) ≤ P o := single_le_sum (fun D _ => nn o D) (mem_univ A)
    refine small.trans ?_
    change P o ≤ 2 * L
    apply le_of_mul_le_mul_left _ hb
    linarith only [ho, mul_nonneg hl.le (hc o)]

section Switch

variable {X Y : Type*}

def Walk3 (R : X → Y → Prop) (x : X) (y : Y) :=
  ∃ (v : Y) (b : X), R x v ∧ R b v ∧ R b y

def Rectangle (R : X → Y → Prop) (a b : X) (u v : Y) :=
  a ≠ b ∧ u ≠ v ∧ R a u ∧ R a v ∧ R b u ∧ R b v

/-- Replace xy and x'y' by xy' and x'y. -/
def switch (R : X → Y → Prop) (x x' : X) (y y' : Y) (a : X) (u : Y) :=
  (R a u ∧ ¬(a = x ∧ u = y) ∧ ¬(a = x' ∧ u = y')) ∨
  (a = x ∧ u = y') ∨ (a = x' ∧ u = y)

variable {R : X → Y → Prop} {x x' a b : X} {y y' u v : Y}

lemma corner (h₁ : ¬ Walk3 R x y') (h₂ : ¬ Walk3 R x' y)
    (ab : a ≠ b) (uv : u ≠ v)
    (au : switch R x x' y y' a u) (av : switch R x x' y y' a v)
    (bu : switch R x x' y y' b u) (bv : switch R x x' y y' b v)
    (xx : x ≠ x') (yy : y ≠ y') : R a u := by
  unfold switch at *
  rcases au with h | ⟨ax, uy⟩ | ⟨ax, uy⟩
  · exact h.1
  · subst a u
    simp [xx, uv.symm] at av
    simp [ab.symm, yy.symm] at bu
    simp [ab.symm, uv.symm, av.2] at bv
    exact (h₁ ⟨v, b, av.1, bv, bu.1⟩).elim
  · subst a u
    simp [xx.symm, uv.symm] at av
    simp [ab.symm, yy] at bu
    simp [ab.symm, uv.symm, av.2] at bv
    exact (h₂ ⟨v, b, av.1, bv, bu.1⟩).elim

/-- Every rectangle after the switch was present before it. -/
theorem no_new (h₁ : ¬ Walk3 R x y') (h₂ : ¬ Walk3 R x' y)
    (xx : x ≠ x') (yy : y ≠ y')
    (after : Rectangle (switch R x x' y y') a b u v) : Rectangle R a b u v := by
  obtain ⟨ab, uv, au, av, bu, bv⟩ := after
  exact ⟨ab, uv,
    corner h₁ h₂ ab uv au av bu bv xx yy,
    corner h₁ h₂ ab uv.symm av au bv bu xx yy,
    corner h₁ h₂ ab.symm uv bu bv au av xx yy,
    corner h₁ h₂ ab.symm uv.symm bv bu av au xx yy⟩

def rectangles [Fintype X] [Fintype Y] (G : X → Y → Prop) :
    Finset (X × X × Y × Y) := by
  classical
  exact univ.filter fun z => Rectangle G z.1 z.2.1 z.2.2.1 z.2.2.2

/-- Strict descent on ordered rectangles. Each unoriented cycle gives four. -/
theorem decrease [Fintype X] [Fintype Y]
    (h₁ : ¬ Walk3 R x y') (h₂ : ¬ Walk3 R x' y) (xx : x ≠ x') (yy : y ≠ y')
    (target : Rectangle R x b y v) :
    (rectangles (switch R x x' y y')).card < (rectangles R).card := by
  classical
  apply card_lt_card
  constructor
  · intro z hz
    exact mem_filter.mpr ⟨mem_univ _, no_new h₁ h₂ xx yy (mem_filter.mp hz).2⟩
  · intro h
    have old : (x,b,y,v) ∈ rectangles R := mem_filter.mpr ⟨mem_univ _, target⟩
    have new : Rectangle (switch R x x' y y') x b y v := (mem_filter.mp (h old)).2
    have bad : switch R x x' y y' x y := new.2.2.1
    simp [switch, xx, yy] at bad

variable [Fintype X] [Fintype Y]

def neighbors (G : X → Y → Prop) (a : X) : Finset Y := by
  classical
  exact univ.filter (G a)

def reach (G : X → Y → Prop) (a : X) : Finset Y := by
  classical
  exact neighbors G a ∪ (neighbors G a).biUnion
    (fun v => (neighbors (flip G) v).biUnion (neighbors G))

lemma reach_iff : y ∈ reach R x ↔ R x y ∨ Walk3 R x y := by
  classical
  simp only [reach, neighbors, mem_union, mem_biUnion, mem_filter, mem_univ, true_and,
    Walk3, flip]
  constructor
  · rintro (h | ⟨v, hv, a, ha, hy⟩)
    · exact Or.inl h
    · exact Or.inr ⟨v, a, hv, ha, hy⟩
  · rintro (h | ⟨v, a, hv, ha, hy⟩)
    · exact Or.inl h
    · exact Or.inr ⟨v, hv, a, ha, hy⟩

lemma reach_bound (D : ℕ) (left : ∀ i, (neighbors R i).card ≤ D)
    (right : ∀ j, (neighbors (flip R) j).card ≤ D) (a : X) :
    (reach R a).card ≤ D + D^3 := by
  classical
  have two (v : Y) : ((neighbors (flip R) v).biUnion (neighbors R)).card ≤ D * D :=
    (card_biUnion_le_card_mul _ _ D (fun i _ => left i)).trans
      (Nat.mul_le_mul_right D (right v))
  unfold reach
  refine (card_union_le _ _).trans (Nat.add_le_add (left a) ?_)
  apply (card_biUnion_le_card_mul _ _ (D * D) (fun v _ => two v)).trans
  rw [show D^3 = D * (D * D) by ring]
  exact Nat.mul_le_mul_right _ (left a)

/-- Given a large matching, choose a second edge with both cross endpoints
outside the forbidden sets. In the lift this is the matching containing xy. -/
theorem choose_switch {I : Type*} [Fintype I]
    (D : ℕ) (left : ∀ i, (neighbors R i).card ≤ D)
    (right : ∀ j, (neighbors (flip R) j).card ≤ D)
    (l : I ↪ X) (r : I ↪ Y) (matching : ∀ i, R (l i) (r i))
    (size : 2 * (D + D^3) < Fintype.card I) (target : Rectangle R x b y v) :
    ∃ i, x ≠ l i ∧ y ≠ r i ∧ ¬R x (r i) ∧ ¬R (l i) y ∧
      (rectangles (switch R x (l i) y (r i))).card < (rectangles R).card := by
  classical
  let A := univ.filter fun i => r i ∈ reach R x
  let B := univ.filter fun i => l i ∈ reach (flip R) y
  have ha : A.card ≤ D + D^3 :=
    (card_le_card_of_injOn r (fun _ hi => (mem_filter.mp hi).2) r.injective.injOn).trans
      (reach_bound D left right x)
  have hb : B.card ≤ D + D^3 :=
    (card_le_card_of_injOn l (fun _ hi => (mem_filter.mp hi).2) l.injective.injOn).trans
      (reach_bound D right left y)
  have small : (A ∪ B).card < (univ : Finset I).card := by
    rw [card_univ]
    rw [two_mul] at size
    exact ((card_union_le _ _).trans (Nat.add_le_add ha hb)).trans_lt size
  have gap : ¬ (univ : Finset I) ⊆ A ∪ B := fun h => not_le_of_gt small (card_le_card h)
  obtain ⟨i, _, free⟩ := not_subset.mp gap
  have h₁ : ¬(R x (r i) ∨ Walk3 R x (r i)) := fun h =>
    free (mem_union.mpr (Or.inl (mem_filter.mpr ⟨mem_univ _, reach_iff.mpr h⟩)))
  have h₂ : ¬(R (l i) y ∨ Walk3 (flip R) y (l i)) := fun h =>
    free (mem_union.mpr (Or.inr (mem_filter.mpr ⟨mem_univ _, reach_iff.mpr h⟩)))
  have xx : x ≠ l i := fun he => h₁ (Or.inl (he.symm ▸ matching i))
  have yy : y ≠ r i := fun he => h₂ (Or.inl (he.symm ▸ matching i))
  refine ⟨i, xx, yy, fun h => h₁ (Or.inl h), fun h => h₂ (Or.inl h),
    decrease (fun h => h₁ (Or.inr h)) ?_ xx yy target⟩
  rintro ⟨w, a', h, g, f⟩
  exact h₂ (Or.inr ⟨a', w, f, g, h⟩)

end Switch

#print axioms without_replacement
#print axioms product_cap
#print axioms expand
#print axioms moment
#print axioms simultaneous
#print axioms corner
#print axioms no_new
#print axioms decrease
#print axioms reach_iff
#print axioms reach_bound
#print axioms choose_switch

end
end LinearBatches
