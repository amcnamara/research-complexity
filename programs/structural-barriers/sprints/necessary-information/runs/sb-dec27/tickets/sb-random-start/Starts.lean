import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/- Numerical decision and sampling lemmas for the three-preparation transfer
   and its one-sided control. The work-tape constructions are external. -/
namespace RandomStart

def direct (branch target fallback : Bool) : Bool :=
  if branch then target else fallback

def cost (answer target : Bool) : Nat := if answer = target then 0 else 1

/-- Counting the incorrect labels gives the exact pointwise error times three. -/
theorem three (branch source target : Bool) (common : branch = false → source = target) :
    cost source target +
      cost (direct branch target false) target +
      cost (direct branch target true) target =
        if branch then cost source target else 1 := by
  cases branch <;> cases source <;> cases target <;> simp_all [cost, direct]

theorem errorBound (branch source target : Bool) (common : branch = false → source = target) :
    cost source target +
      cost (direct branch target false) target +
      cost (direct branch target true) target ≤ 1 := by
  rw [three _ _ _ common]
  cases branch <;> simp [cost]
  split <;> omega

/-- If two possible starts each satisfy a pointwise loss bound in mixture,
one single start is correct on the whole domain when the error is below half. -/
theorem twoStarts {X : Type*} (A B target : X → Bool) (p eps : ℝ)
    (small : 2 * eps < 1)
    (risk : ∀ x, (if A x = target x then (0:ℝ) else p) +
                 (if B x = target x then (0:ℝ) else 1-p) ≤ eps) :
    A = target ∨ B = target := by
  by_cases h : p > eps
  · left
    funext x
    by_contra ne
    have r := risk x
    rw [if_neg ne] at r
    split at r <;> linarith
  · right
    funext x
    by_contra ne
    have r := risk x
    rw [if_neg ne] at r
    split at r <;> linarith

/-- In a selected triple the declared sign follows selected routes in all
trials. 'hit' denotes whether the actual positive is reported at least once
in that group. Soundness rules out a report for a different sign. -/
def report (declared actual hit : Bool) : Bool :=
  (declared == actual) && hit

def bad (declared actual hit : Bool) : Bool :=
  (declared == actual) && !hit

theorem charge (d x y s r h k : Bool)
    (shared : report d (x ^^ s) h = report d (y ^^ r) k)
    (wrong : (x ^^ y) ≠ (s ^^ r)) :
    bad d (x ^^ s) h = true ∨ bad d (y ^^ r) k = true := by
  decide +revert

/-- Bound the bias of a whole set of selected triples, counting distinct
group labels separately even if they encode the same equation. -/
theorem slotBias {I : Type*} (T : Finset I)
    (d x y s r h k : I → Bool) (U : ℝ)
    (shared : ∀ i ∈ T, report (d i) (x i ^^ s i) (h i) = report (d i) (y i ^^ r i) (k i))
    (many : U ≤ 4 * (T.card : ℝ))
    (left : 64 * ((T.filter fun i => bad (d i) (x i ^^ s i) (h i)).card : ℝ) ≤ U)
    (right : 64 * ((T.filter fun i => bad (d i) (y i ^^ r i) (k i)).card : ℝ) ≤ U) :
    U / 16 ≤ ((T.filter fun i => (x i ^^ y i) = (s i ^^ r i)).card : ℝ) -
      (T.card : ℝ) / 2 := by
  classical
  let A := T.filter fun i => bad (d i) (x i ^^ s i) (h i)
  let B := T.filter fun i => bad (d i) (y i ^^ r i) (k i)
  let P := fun i => (x i ^^ y i) = (s i ^^ r i)
  have sub : T.filter (fun i => ¬ P i) ⊆ A ∪ B := by
    intro i hi
    obtain ⟨ht, hw⟩ := Finset.mem_filter.mp hi
    rcases charge _ _ _ _ _ _ _ (shared i ht) hw with l | m
    · exact Finset.mem_union.mpr (.inl (Finset.mem_filter.mpr ⟨ht, l⟩))
    · exact Finset.mem_union.mpr (.inr (Finset.mem_filter.mpr ⟨ht, m⟩))
  have count : T.card ≤ (T.filter P).card + (A.card + B.card) := by
    have hu := (Finset.card_le_card sub).trans (Finset.card_union_le A B)
    have cover : T ⊆ (T.filter P) ∪ T.filter (fun i => ¬ P i) := by
      intro i hi
      by_cases p : P i
      · exact Finset.mem_union.mpr (.inl (Finset.mem_filter.mpr ⟨hi,p⟩))
      · exact Finset.mem_union.mpr (.inr (Finset.mem_filter.mpr ⟨hi,p⟩))
    have ht := (Finset.card_le_card cover).trans (Finset.card_union_le _ _)
    omega
  have realcount : (T.card : ℝ) ≤ ((T.filter P).card : ℝ) + ((A.card : ℝ) + B.card) := by
    exact_mod_cast count
  change 64 * (A.card : ℝ) ≤ U at left
  change 64 * (B.card : ℝ) ≤ U at right
  change U / 16 ≤ ((T.filter P).card : ℝ) - (T.card : ℝ) / 2
  linarith [Nat.cast_nonneg (α := ℝ) T.card]

/-- Squared sensitivity sum for the two identity lists. -/
theorem incidence {I : Type*} (S : Finset I)
    (a b : I → ℝ) (M : ℝ)
    (ha : ∑ i ∈ S, (a i)^2 ≤ M)
    (hb : ∑ i ∈ S, (b i)^2 ≤ M) :
    ∑ i ∈ S, (a i + b i)^2 ≤ 4*M := by
  have term (i : I) (_ : i ∈ S) :
      (a i + b i)^2 ≤ 2 * (a i)^2 + 2 * (b i)^2 := by
    nlinarith [sq_nonneg (a i - b i)]
  have total := Finset.sum_le_sum term
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum] at total
  linarith

#print axioms three
#print axioms errorBound
#print axioms twoStarts
#print axioms charge
#print axioms slotBias
#print axioms incidence
end RandomStart
