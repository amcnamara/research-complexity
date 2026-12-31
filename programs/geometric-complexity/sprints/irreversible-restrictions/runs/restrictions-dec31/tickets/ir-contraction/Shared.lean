import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Single-price calculation for (7)-(9). A slot is either an apex or a base
   carrying a normalized plane vector. Repeated labels are allowed. The sum
   of the weighted plane vectors is constrained jointly. -/
namespace Contraction

open Finset
noncomputable section

variable {I K Z : Type} [Fintype K]

structure Choice (I K Z : Type) where
  mass : K → ℝ
  label : K → I
  kind : K → Option Z

variable (admit : (K → ℝ) → (K → Option Z) → Prop)

def legal (x : Choice I K Z) : Prop :=
  (∀ k, 0 ≤ x.mass k) ∧ (∑ k, x.mass k) = 1 ∧ admit x.mass x.kind

def value (p : I → ℝ) (r : I → Option Z → ℝ) (x : Choice I K Z) : ℝ :=
  ∑ k, x.mass k * (p (x.label k) + r (x.label k) (x.kind k))

def best (p : I → ℝ) (r : I → Option Z → ℝ) (x : Choice I K Z) : Prop :=
  legal admit x ∧ ∀ y, legal admit y → value p r y ≤ value p r x

def raised (r f : I → Option Z → ℝ) (i : I) (z : Option Z) := r i z + f i z

variable {admit} {p : I → ℝ} {r f : I → Option Z → ℝ} {x : Choice I K Z}

/-- At an occupied slot any feasible change of that slot alone can only hurt. -/
theorem localMax (opt : best admit p r x) {k : K} (used : 0 < x.mass k)
    (j : I) (z : Option Z) (ok : K → Option Z)
    (same : ∀ h, h ≠ k → ok h = x.kind h)
    (atK : ok k = z) (feas : admit x.mass ok) :
    p j + r j z ≤ p (x.label k) + r (x.label k) (x.kind k) := by
  classical
  let y : Choice I K Z := ⟨x.mass, Function.update x.label k j, ok⟩
  have legalY : legal admit y := ⟨opt.1.1, opt.1.2.1, feas⟩
  by_contra! bad
  apply (not_lt_of_ge (opt.2 y legalY))
  unfold value
  apply Finset.sum_lt_sum
  · intro h _
    by_cases hk : h = k
    · subst h
      simpa [y, atK] using (mul_lt_mul_of_pos_left bad used).le
    · simp [y, Function.update_of_ne hk, same h hk]
  · exact ⟨k, mem_univ _, by simpa [y, atK] using mul_lt_mul_of_pos_left bad used⟩

theorem gap {L : ℝ} (opt : best admit p r x)
    (bound : ∀ i z, -L ≤ r i z ∧ r i z ≤ L)
    {k : K} (used : 0 < x.mass k) (j : I) :
    p j - 2*L ≤ p (x.label k) := by
  have h := localMax opt used j (x.kind k) x.kind (by intros; rfl) rfl opt.1.2.2
  linarith only [h, (bound j (x.kind k)).1, (bound (x.label k) (x.kind k)).2]

theorem upper {h : ℝ} (ok : legal admit x)
    (cap : ∀ i z, f i z ≤ h) : value p (raised r f) x ≤ value p r x + h := by
  have e : (∑ k, x.mass k * h) = h := by rw [← Finset.sum_mul, ok.2.1, one_mul]
  calc
    _ ≤ ∑ k, (x.mass k * (p (x.label k) + r (x.label k) (x.kind k)) + x.mass k * h) := by
      refine Finset.sum_le_sum fun k _ => ?_
      rw [← mul_add, raised, ← add_assoc]
      exact mul_le_mul_of_nonneg_left (add_le_add_left (cap _ _) _) (ok.1 k)
    _ = _ := by rw [Finset.sum_add_distrib, e, value]

theorem exactValue {h : ℝ} (ok : legal admit x)
    (full : ∀ k, 0 < x.mass k → f (x.label k) (x.kind k) = h) :
    value p (raised r f) x = value p r x + h := by
  have e : (∑ k, x.mass k * h) = h := by rw [← Finset.sum_mul, ok.2.1, one_mul]
  calc
    _ = ∑ k, (x.mass k * (p (x.label k) + r (x.label k) (x.kind k)) + x.mass k * h) := by
      refine Finset.sum_congr rfl fun k _ => ?_
      rcases (ok.1 k).eq_or_lt with hk | hk
      · simp [← hk]
      · rw [raised, full k hk]; ring
    _ = _ := by rw [Finset.sum_add_distrib, e, value]

theorem valueBound {L : ℝ} (ok : legal admit x)
    (bound : ∀ i z, -L ≤ r i z ∧ r i z ≤ L)
    (j : I) (top : ∀ i, p i ≤ p j) : value p r x ≤ p j + L := by
  calc
    _ ≤ ∑ k, x.mass k * (p j + L) := by
      refine Finset.sum_le_sum fun k _ => mul_le_mul_of_nonneg_left ?_ (ok.1 k)
      exact add_le_add (top _) (bound _ _).2
    _ = _ := by rw [← Finset.sum_mul, ok.2.1, one_mul]

/-- A negative optimum away from the second branch gets the full target
    increment at each positive-mass slot. The label can move without changing
    feasibility. An apex can also be replaced by a base at the origin. -/
theorem allFull [DecidableEq K] {L l h : ℝ} (pos : 0 < L)
    (opt : best admit p r x) (win : l < value p r x)
    (bound : ∀ i z, -L ≤ r i z ∧ r i z ≤ L) (j : I) (top : ∀ i, p i ≤ p j)
    (z₀ : Z)
    (replaceApex : ∀ k, x.kind k = none →
      admit x.mass (Function.update x.kind k (some z₀)))
    (g : I → ℝ) (guard : ∀ i, p i + g i + 5*L ≤ l)
    (base : ∀ i, g i < 0 → ∀ z, f i (some z) = h)
    (apex : ∀ i, g i < 0 → r i (some z₀) ≤ r i none → f i none = h) :
    ∀ k, 0 < x.mass k → f (x.label k) (x.kind k) = h := by
  intro k used
  have safe : g (x.label k) < 0 := by
    linarith only [guard (x.label k), valueBound opt.1 bound j top,
      gap opt bound used j, win, pos]
  cases kind : x.kind k with
  | some z => exact base _ safe z
  | none =>
    have z := localMax opt used (x.label k) (some z₀)
      (Function.update x.kind k (some z₀))
      (fun _ ne => Function.update_of_ne ne _ _) (Function.update_self _ _ _)
      (replaceApex k kind)
    rw [kind] at z
    exact apex _ safe (by linarith only [z])

theorem supports [DecidableEq K] {L l h : ℝ} {y : Choice I K Z} (pos : 0 < L)
    (opt : best admit p r x) (opt' : best admit p (raised r f) y)
    (bound : ∀ i z, -L ≤ r i z ∧ r i z ≤ L) (j : I) (top : ∀ i, p i ≤ p j)
    (z₀ : Z)
    (replaceApex : ∀ k, x.kind k = none →
      admit x.mass (Function.update x.kind k (some z₀)))
    (g : I → ℝ) (guard : ∀ i, p i + g i + 5*L ≤ l)
    (cap : ∀ i z, f i z ≤ h)
    (base : ∀ i, g i < 0 → ∀ z, f i (some z) = h)
    (apex : ∀ i, g i < 0 → r i (some z₀) ≤ r i none → f i none = h) :
    max (l+h) (value p (raised r f) y) = max l (value p r x) + h := by
  rw [← max_add_add_right]
  apply le_antisymm
  · exact max_le_max le_rfl ((upper opt'.1 cap).trans
      (add_le_add_right (opt.2 y opt'.1) _))
  · rcases le_or_gt (value p r x) l with hw | hw
    · exact max_le (le_max_left _ _) ((add_le_add_right hw h).trans (le_max_left _ _))
    have hit := allFull pos opt hw bound j top z₀ replaceApex g guard base apex
    have ge := opt'.2 x opt.1
    rw [exactValue opt.1 hit] at ge
    exact max_le_max le_rfl ge

#print axioms gap
#print axioms allFull
#print axioms supports

end
end Contraction
