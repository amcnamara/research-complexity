import Mathlib.Algebra.Field.ZMod
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! A draw on the binary vector space E. Count ordered pairs of
unequal readings instead of assuming moments or independence. -/
namespace SubsetPartition
open Finset
open scoped Classical
local notation "F" => ZMod 2
variable {E I : Type*} [AddCommGroup E] [Module F E]

def digit (x : F) : ℤ := if x = 0 then 0 else 1

lemma binary (x : F) : x = 0 ∨ x = 1 := by revert x; decide

lemma xor_value (x y : F) :
    digit (x + y) = digit x + digit y - 2 * digit x * digit y := by
  rcases binary x with rfl|rfl <;> rcases binary y with rfl|rfl <;> decide

lemma twice_zero (x : E) : x + x = 0 := by
  simpa only [add_smul, one_smul, zero_smul] using
    congrArg (fun z : F => z • x) (show (1:F) + 1 = 0 by decide)

/-- A single extra row per functional irrespective of the column. -/
abbrev weight (v : I → E) (A : Finset I) (f : Module.Dual F E) : ℤ :=
  ∑ i ∈ A, digit (f (v i))

def extra (v : I → E) (A : Finset I) (f : Module.Dual F E) : ℤ :=
  2 * weight v A f * (weight v A f - 2) + 2 * digit (f (∑ i ∈ A, v i))

theorem extra_nonneg (v : I → E) (A : Finset I) (f : Module.Dual F E) :
    0 ≤ extra v A f := by
  have hz : 0 ≤ digit (f (∑ i ∈ A, v i)) := by unfold digit; split <;> decide
  unfold extra
  by_cases h : weight v A f = 1
  · have cast_bit (z : F) : (digit z : F) = z := by
      rcases binary z with rfl|rfl <;> decide
    have cast_sum : (weight v A f : F) = f (∑ i ∈ A, v i) := by
      simp only [weight, Int.cast_sum, cast_bit, map_sum]
    rw [h, Int.cast_one] at cast_sum
    rw [h, ← cast_sum]
    decide
  · rcases (show weight v A f ≤ 0 ∨ 2 ≤ weight v A f by omega) with hl|hr
    · nlinarith
    · nlinarith

theorem dual_size (U : Type*) [AddCommGroup U] [Module F U] [Fintype U]
    [Fintype (Module.Dual F U)] :
    Fintype.card (Module.Dual F U) = Fintype.card U :=
  (Fintype.card_congr (Module.finBasis F U).toDualEquiv.toEquiv).symm

variable (D : Submodule F E) [Fintype D.dualAnnihilator]

lemma balance (x : E) (hx : x ∉ D) :
    2 * ∑ f : D.dualAnnihilator, digit (f.val x) =
      (Fintype.card D.dualAnnihilator : ℤ) := by
  have hn := mt (Subspace.forall_mem_dualAnnihilator_apply_eq_zero_iff D x).mp hx
  push_neg at hn
  obtain ⟨g, hg, hn⟩ := hn
  let a : D.dualAnnihilator := ⟨g,hg⟩
  have h := Equiv.sum_comp (Equiv.addLeft a)
    (fun f : D.dualAnnihilator => digit (f.val x))
  have flip (f : D.dualAnnihilator) : digit ((a + f).val x) = 1 - digit (f.val x) := by
    change digit (g x + f.val x) = _
    rw [(binary (g x)).resolve_left hn]
    rcases binary (f.val x) with ht|ht <;> rw [ht] <;> decide
  change (∑ f : D.dualAnnihilator, digit ((a + f).val x)) = _ at h
  simp only [flip, sum_sub_distrib, sum_const, card_univ, nsmul_eq_mul, mul_one] at h
  linarith

/-- For this reading the ordered pairs with different bits number twice
the product of the two class sizes. -/
def differences (v : I → E) (S : Finset I) (f : Module.Dual F E) : ℤ :=
  ∑ i ∈ S, ∑ k ∈ S, digit (f (v i + v k))

lemma differences_eq (v : I → E) (S : Finset I) (f : Module.Dual F E) :
    differences v S f = 2 * weight v S f * ((S.card : ℤ) - weight v S f) := by
  simp only [differences, weight, map_add, xor_value, sum_sub_distrib, sum_add_distrib,
    sum_const, nsmul_eq_mul, ← mul_sum, ← sum_mul]
  ring

lemma hit_weight (v : I → E) (S : Finset I) (hv : ∀ i ∈ S, v i ∉ D) :
    2 * ∑ f : D.dualAnnihilator, weight v S f.val =
      (S.card : ℤ) * Fintype.card D.dualAnnihilator := by
  unfold weight
  rw [sum_comm, mul_sum]
  calc
    _ = ∑ _i ∈ S, (Fintype.card D.dualAnnihilator : ℤ) :=
      sum_congr rfl fun i hi => balance D _ (hv i hi)
    _ = _ := by rw [sum_const, nsmul_eq_mul]

lemma hit_differences (v : I → E) (S : Finset I)
    (hd : ∀ i ∈ S, ∀ k ∈ S, i ≠ k → v i + v k ∉ D) :
    2 * ∑ f : D.dualAnnihilator, differences v S f.val =
      (S.card : ℤ) * (S.card - 1 : ℤ) * Fintype.card D.dualAnnihilator := by
  let n : ℤ := Fintype.card D.dualAnnihilator
  have row (i : I) (hi : i ∈ S) :
      2 * (∑ f : D.dualAnnihilator, ∑ k ∈ S, digit (f.val (v i + v k))) =
        (S.card - 1 : ℤ) * n := by
    rw [sum_comm, mul_sum]
    calc
      _ = ∑ k ∈ S, (n - if i = k then n else 0) := by
        refine sum_congr rfl fun k hk => ?_
        by_cases h : i = k
        · subst k
          simp [twice_zero, digit]
        · rw [if_neg h, sub_zero]
          exact balance D _ (hd i hi k hk h)
      _ = _ := by rw [sum_sub_distrib, sum_const, nsmul_eq_mul, sum_ite_eq,
                       if_pos hi, sub_mul, one_mul]
  unfold differences
  rw [sum_comm, mul_sum]
  calc
    _ = ∑ _i ∈ S, (S.card - 1 : ℤ) * n := sum_congr rfl row
    _ = _ := by rw [sum_const, nsmul_eq_mul, ← mul_assoc]

noncomputable def mark (x : E) : ℤ := if x ∈ D then 1 else 0

lemma total_digit (x : E) :
    (Fintype.card D.dualAnnihilator : ℤ) * mark D x +
      2 * ∑ f : D.dualAnnihilator, digit (f.val x) =
      Fintype.card D.dualAnnihilator := by
  by_cases hx : x ∈ D
  · have hz (f : D.dualAnnihilator) : f.val x = 0 :=
      (Submodule.mem_dualAnnihilator f.val).mp f.property x hx
    simp [mark, hx, hz, digit]
  · simp [mark, hx, balance D x hx]

/-- Clear the two denominators of the real entry identity. The weights
in extra depend on the entire row. Only the summation domain uses D. -/
theorem payment [DecidableEq I] (v : I → E) (A W : Finset I)
    (outside : ∀ i, i ∉ W → v i ∈ D)
    (single : ∀ i ∈ W, v i ∉ D)
    (pair : ∀ i ∈ W, ∀ k ∈ W, i ≠ k → v i + v k ∉ D) :
    2 * ((Fintype.card D.dualAnnihilator : ℤ) * mark D (∑ i ∈ A, v i) +
      ∑ f : D.dualAnnihilator, extra v A f.val) =
    (Fintype.card D.dualAnnihilator : ℤ) * ((A ∩ W).card - 1 : ℤ) *
      ((A ∩ W).card - 2 : ℤ) := by
  let S := A ∩ W
  have sub : S ⊆ W := inter_subset_right
  have h1 := hit_weight D v S (fun i hi => single i (sub hi))
  have h2 := hit_differences D v S
    (fun i hi k hk => pair i (sub hi) k (sub hk))
  have h3 := total_digit D (∑ i ∈ A, v i)
  have point (f : D.dualAnnihilator) :
      extra v A f.val = 2 * ((S.card : ℤ) - 2) * weight v S f.val -
        differences v S f.val + 2 * digit (f.val (∑ i ∈ A, v i)) := by
    have hw : weight v S f.val = weight v A f.val := by
      refine sum_subset (inter_subset_left : S ⊆ A) fun i hi h => ?_
      have hn : i ∉ W := fun hw => h (mem_inter.mpr ⟨hi,hw⟩)
      rw [(Submodule.mem_dualAnnihilator _).mp f.property _ (outside i hn)]
      rfl
    rw [extra, ← hw, differences_eq]
    ring
  simp_rw [point]
  rw [sum_add_distrib, sum_sub_distrib, ← mul_sum, ← mul_sum]
  change _ = (Fintype.card D.dualAnnihilator : ℤ) * ((S.card : ℤ) - 1) * (S.card - 2)
  linear_combination 2 * ((S.card : ℤ) - 2) * h1 - h2 + 2 * h3

/-- The partial table rules follow from the same hypotheses. -/
theorem prescribed [DecidableEq I] (v : I → E) (A W : Finset I)
    (outside : ∀ i, i ∉ W → v i ∈ D)
    (single : ∀ i ∈ W, v i ∉ D)
    (pair : ∀ i ∈ W, ∀ k ∈ W, i ≠ k → v i + v k ∉ D) :
    ((A ∩ W).card = 0 → mark D (∑ i ∈ A, v i) = 1) ∧
    ((A ∩ W).card = 1 ∨ (A ∩ W).card = 2 → mark D (∑ i ∈ A, v i) = 0) := by
  constructor
  · intro h
    have hx : ∑ i ∈ A, v i ∈ D := by
      refine D.sum_mem fun i hi => outside i fun hw => ?_
      have hpos := card_pos.mpr (show (A ∩ W).Nonempty from ⟨i, mem_inter.mpr ⟨hi,hw⟩⟩)
      omega
    exact if_pos hx
  · intro h
    have eqn := payment D v A W outside single pair
    have he : 0 ≤ ∑ f : D.dualAnnihilator, extra v A f.val :=
      sum_nonneg fun f _ => extra_nonneg _ _ _
    have hp : 0 < (Fintype.card D.dualAnnihilator : ℤ) :=
      Int.ofNat_pos.mpr Fintype.card_pos
    unfold mark at *
    split
    · rename_i hx
      rcases h with h|h <;> simp [h,hx] at eqn <;> omega
    · rfl

/- A rectangle has row predicate "colour is c" and column predicate
"draw is d and c is accepted". The index includes its draw. -/
section Rectangles
variable {R C B : Type*} {L : B → Type*}
    (colour : (d : B) → R → L d) (assign : C → B)
    (accept : (d : B) → L d → C → Prop)

def entry (r : R) (w : C) (p : Sigma L) : Prop :=
  colour p.1 r = p.2 ∧ (assign w = p.1 ∧ accept p.1 p.2 w)

theorem unique_index (r : R) (w : C) (p : Sigma L) :
    entry colour assign accept r w p ↔
    p = ⟨assign w, colour (assign w) r⟩ ∧ accept (assign w) (colour (assign w) r) w := by
  constructor
  · obtain ⟨d,c⟩ := p
    rintro ⟨hc,hd,h⟩
    change colour d r = c at hc
    change assign w = d at hd
    subst d c
    exact ⟨rfl,h⟩
  · rintro ⟨rfl,h⟩
    exact ⟨rfl,rfl,h⟩
end Rectangles

#print axioms extra_nonneg
#print axioms dual_size
#print axioms balance
#print axioms hit_differences
#print axioms payment
#print axioms prescribed
#print axioms unique_index
end SubsetPartition
