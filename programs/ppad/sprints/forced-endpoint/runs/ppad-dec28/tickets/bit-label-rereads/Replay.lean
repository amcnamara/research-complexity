import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Prod

/- Blocks are numbered 0 through n. A trace records the entering state
   and the state after the last block. The block transition is allowed
   to depend on the block number. -/
namespace Reread

structure Scan (J Q : Type) (n : ℕ) where
  trace : (J → Bool) → ℕ → Q
  reads : ℕ → J → Prop
  ok : Q → Prop
  start : ∀ x y, trace x 0 = trace y 0
  step : ∀ i, i ≤ n → ∀ x y, trace x i = trace y i →
    (∀ j, reads i j → x j = y j) → trace x (i+1) = trace y (i+1)

variable {J Q A : Type} {n : ℕ}

namespace Scan

def accepts (s : Scan J Q n) (x : J → Bool) := s.ok (s.trace x (n+1))
def Yes (s : Scan J Q n) := {x : J → Bool // s.accepts x}

def mix (s : Scan J Q n) (home : J → ℕ) (xs : ℕ → s.Yes) : J → Bool :=
  fun j => (xs (home j)).val j

def tag (s : Scan J Q n) (code : s.Yes → A) (x : s.Yes) : (Fin n → Q) × A :=
  (fun i => s.trace x.val (i.val + 1), code x)

/-- A common tag licenses an arbitrary choice of one accepted word
    for each block. Only names used outside their home need a code. -/
theorem replay (s : Scan J Q n) (home : J → ℕ) (code : s.Yes → A)
    (shared : ∀ x y : s.Yes, code x = code y →
      ∀ i, i ≤ n → ∀ j, s.reads i j → home j ≠ i → x.val j = y.val j)
    (xs : ℕ → s.Yes) (same : ∀ i, s.tag code (xs i) = s.tag code (xs 0)) :
    s.accepts (s.mix home xs) := by
  have agree : ∀ i, i ≤ n → ∀ j, s.reads i j →
      s.mix home xs j = (xs i).val j := by
    intro i hi j hj
    unfold mix
    by_cases h : home j = i
    · rw [h]
    · have e := congrArg Prod.snd ((same (home j)).trans (same i).symm)
      exact shared _ _ e i hi j hj h
  have boundary : ∀ i, i ≤ n →
      s.trace (s.mix home xs) i = s.trace (xs i).val i := by
    intro i
    induction i with
    | zero => exact fun _ => s.start _ _
    | succ i ih =>
      intro h
      have hi : i ≤ n := Nat.le_of_succ_le h
      refine (s.step i hi _ _ (ih hi) (agree i hi)).trans ?_
      have e := congrArg Prod.fst ((same i).trans (same (i+1)).symm)
      exact congrFun e (⟨i, h⟩ : Fin n)
  unfold accepts
  rw [s.step n le_rfl _ _ (boundary n le_rfl) (agree n le_rfl)]
  exact (xs n).property

/-- This form allows a separate, combinatorial lower bound on the
    alphabet of any labelling closed under mixtures of its classes. -/
theorem tag_bound (s : Scan J Q n) [Fintype Q] [Fintype A]
    (home : J → ℕ) (code : s.Yes → A)
    (shared : ∀ x y : s.Yes, code x = code y →
      ∀ i, i ≤ n → ∀ j, s.reads i j → home j ≠ i → x.val j = y.val j)
    (L : ℕ)
    (lower : ∀ (T : Type) [Fintype T] (f : s.Yes → T),
      (∀ xs : ℕ → s.Yes, (∀ i, f (xs i) = f (xs 0)) →
        s.accepts (s.mix home xs)) → L ≤ Fintype.card T) :
    L ≤ Fintype.card Q ^ n * Fintype.card A := by
  have h := lower _ (s.tag code) (s.replay home code shared)
  simpa only [Fintype.card_prod, Fintype.card_fun, Fintype.card_fin] using h

#print axioms replay
#print axioms tag_bound
end Scan
end Reread
