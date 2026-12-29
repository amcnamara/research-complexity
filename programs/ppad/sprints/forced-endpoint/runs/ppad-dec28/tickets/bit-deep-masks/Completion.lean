import Mathlib.Data.Nat.Basic
import Mathlib.Tactic

/-!
The partial completion check when a simultaneous set of designated
parent predicates can be tested. No existence of a graph oracle is
postulated by the finite set argument below.
-/

namespace Completion

variable {A : Type}

/-- A prescribed value (fixed field or root) or a deterministic
function of one earlier value. -/
inductive Rule (A : Type) where
  | fixed (a : A)
  | atParent (p : ℕ) (f : A → A)

def value (r : Rule A) (v : ℕ → A) : A :=
  match r with
  | .fixed a => a
  | .atParent p f => f (v p)

def earlier (r : Rule A) (j : ℕ) : Prop :=
  match r with
  | .fixed _ => True
  | .atParent p _ => p < j

def valid (r : ℕ → Rule A) (n : ℕ) (v : ℕ → A) : Prop :=
  ∀ j < n, v j = value (r j) v

lemma local_value {r : Rule A} {j : ℕ} (h : earlier r j)
    {x y : ℕ → A} (eq : ∀ k < j, x k = y k) :
    value r x = value r y := by
  cases r with
  | fixed _ => rfl
  | atParent p f => exact congrArg f (eq p h)

theorem extend {r : ℕ → Rule A} (top : ∀ j, earlier (r j) j)
    {x : ℕ → A} {n : ℕ} (h : valid r n x) :
    valid r (n+1) (Function.update x n (value (r n) x)) := by
  have agree : ∀ k < n, Function.update x n (value (r n) x) k = x k := by
    intro k hk
    exact Function.update_of_ne (Nat.ne_of_lt hk) _ _
  intro j hj
  rw [local_value (top j) (x := Function.update x n (value (r n) x))
    (y := x) (fun k hk => agree k (by omega))]
  by_cases hjn : j = n
  · subst j
    exact Function.update_self _ _ _
  · exact (agree j (by omega)).trans (h j (by omega))

theorem uniquePrefix {r : ℕ → Rule A} (top : ∀ j, earlier (r j) j)
    {x y : ℕ → A} {n : ℕ} (hx : valid r n x) (hy : valid r n y) :
    ∀ j < n, x j = y j := by
  intro j
  induction j using Nat.strong_induction_on with
  | h j ih =>
    intro hj
    exact (hx j hj).trans
      ((local_value (top j) (fun k hk => ih k hk (by omega))).trans (hy j hj).symm)

/-- The partial check also suffices after arbitrary values have been
supplied beyond the verified portion. -/
theorem noFuture {r : ℕ → Rule A} (top : ∀ j, earlier (r j) j)
    {x y : ℕ → A} {n : ℕ} (hx : valid r n x)
    (agree : ∀ j < n, x j = y j) : valid r n y := by
  intro j hj
  exact (agree j hj).symm.trans
    ((hx j hj).trans (local_value (top j) (fun k hk => agree k (by omega))))

/-- Each requested predicate selects a test and the answers for all
receivers in a test are conjoined. Repeated parents are unrestricted. -/
theorem grouped {J K T : Type} (parent : J → K) (test : J → T)
    (F : J → A → Prop) (v : K → A) (role : T → Prop)
    (panel : ∀ t, role t ↔ ∀ j, test j = t → F j (v (parent j))) :
    (∀ t, role t) ↔ ∀ j, F j (v (parent j)) := by
  constructor
  · exact fun h j => (panel (test j)).mp (h (test j)) j rfl
  · exact fun h t => (panel t).mpr fun j _ => h j

#print axioms extend
#print axioms uniquePrefix
#print axioms noFuture
#print axioms grouped
end Completion
