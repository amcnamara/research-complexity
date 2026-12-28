import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Multiset.AddSub
import Mathlib.Algebra.Order.Field.Defs
import Mathlib.Tactic.Linarith

/- Covers the adaptive projection used in the named-ball experiment.
A transcript is a multiset of requested name and answer pairs. Its mass
is zero on contradictions and unchanged by repeated copies of a pair.
Those semantics supply the one-step splitting equation used below. -/

namespace UpperReview

inductive Query (X Y : Type) where
  | stop
  | ask (x : X) (next : Y → Query X Y)

variable {X Y K : Type} [Fintype Y] [Field K]

abbrev Record (X Y : Type) := Multiset (X × Y)

def fits : Query X Y → ℕ → Prop
  | .stop, _ => True
  | .ask _ _, 0 => False
  | .ask _ next, n+1 => ∀ a, fits (next a) n

/-- Sum over the leaves of the decision tree. -/
def leaves (t : Query X Y) (f : Record X Y → K) : K :=
  match t with
  | .stop => f 0
  | .ask x next => ∑ a, leaves (next a) (fun z => f ((x,a) ::ₘ z))

/-- Splitting one mass at a time, including for a question already answered. -/
def splits (k : ℕ) (p : Record X Y → K) : Prop :=
  ∀ z, z.card < k → ∀ x, (∑ a, p ((x,a) ::ₘ z)) = p z

theorem mass {k : ℕ} {p : Record X Y → K} (hp : splits k p)
    (t : Query X Y) {n : ℕ} (ht : fits t n)
    (b : Record X Y) (cap : b.card + n ≤ k) :
    leaves t (fun z => p (z + b)) = p b := by
  induction t generalizing n b with
  | stop => simp [leaves]
  | ask x next ih =>
    cases n with
    | zero => exact False.elim ht
    | succ n =>
      rw [leaves, ← hp b (by omega) x]
      refine Finset.sum_congr rfl fun a _ => ?_
      have hh := ih a (n := n) (ht a) ((x,a) ::ₘ b) (by
        rw [Multiset.card_cons]
        omega)
      simpa only [Multiset.cons_add, Multiset.add_cons] using hh

theorem leafCongr (t : Query X Y) {n : ℕ} (ht : fits t n)
    (f g : Record X Y → K) (eq : ∀ z, z.card ≤ n → f z = g z) :
    leaves t f = leaves t g := by
  induction t generalizing n f g with
  | stop => exact eq 0 (by simp)
  | ask x next ih =>
    cases n with
    | zero => exact False.elim ht
    | succ n =>
      rw [leaves, leaves]
      refine Finset.sum_congr rfl fun a _ => ih a (n := n) (ht a) _ _ ?_
      intro z hz
      apply eq
      rw [Multiset.card_cons]
      omega

/-- A second adaptive exploration, summed out, leaves the original observable
unchanged, even with an earlier fixed transcript b. -/
theorem projection {k n m : ℕ} {p : Record X Y → K} (hp : splits k p)
    (t u : Query X Y) (ht : fits t n) (hu : fits u m)
    (b : Record X Y) (cap : b.card + n + m ≤ k) (f : Record X Y → K) :
    leaves t (fun z => f z * leaves u (fun w => p (w + (z + b)))) =
    leaves t (fun z => f z * p (z + b)) := by
  refine leafCongr t ht _ _ fun z hz => ?_
  rw [mass hp u hu (z + b) (by rw [Multiset.card_add]; omega)]

/-- Interchange the order of two leaf sums. -/
theorem interchange (t u : Query X Y) (f : Record X Y → Record X Y → K) :
    leaves t (fun z => leaves u (f z)) =
    leaves u (fun w => leaves t (fun z => f z w)) := by
  induction t generalizing f with
  | stop => rfl
  | ask x next ih =>
    rw [leaves]
    simp only [leaves, fun a => ih a (fun z => f ((x,a) ::ₘ z))]
    clear ih
    induction u generalizing f with
    | stop => rfl
    | ask y more h =>
      simp only [leaves]
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun a _ => ?_
      exact h a (fun z w => f z ((y,a) ::ₘ w))

#print axioms mass
#print axioms projection
#print axioms interchange
end UpperReview
