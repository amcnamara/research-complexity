import Mathlib.Data.Finset.Card
import Mathlib.Data.Rat.Cast.Order
import Mathlib.Tactic.Linarith

/-! Gate counting and the final short term for an exact full-rank test.
The two finite laws, their local compression bounds and the final DNF
representation are inputs. The gate order permits arbitrary repeated uses. -/

namespace RankSource

structure Law (X : Type) where
  mass : (X → Prop) → ℚ
  empty : mass (fun _ => False) = 0
  mono : ∀ {P Q}, (∀ x, P x → Q x) → mass P ≤ mass Q
  union : ∀ P Q, mass (fun x => P x ∨ Q x) ≤ mass P + mass Q

variable {X : Type}

inductive Wire (X : Type)
  | input (test : X → Prop)
  | gate (j : ℕ)

abbrev Values (X : Type) := ℕ → X → Prop

def Wire.read (a : Wire X) (f : Values X) (x : X) : Prop :=
  match a with
  | .input t => t x
  | .gate j => f j x

def Wire.before (a : Wire X) (i : ℕ) : Prop :=
  match a with
  | .input _ => True
  | .gate j => j < i

theorem Wire.mono {a : Wire X} {i : ℕ} {f g : Values X} {x : X}
    (ok : a.before i) (prev : ∀ j < i, f j x → g j x) :
    a.read f x → a.read g x := by
  cases a with
  | input => exact id
  | gate j => exact prev j ok

structure Gate (X : Type) where
  left : Wire X
  right : Wire X
  andGate : Bool

def Gate.before (a : Gate X) (i : ℕ) : Prop :=
  a.left.before i ∧ a.right.before i

def Gate.eval (a : Gate X) (f : Values X) (x : X) : Prop :=
  if a.andGate then a.left.read f x ∧ a.right.read f x
  else a.left.read f x ∨ a.right.read f x

theorem Gate.mono {a : Gate X} {i : ℕ} {f g : Values X} {x : X}
    (ok : a.before i) (prev : ∀ j < i, f j x → g j x) :
    a.eval f x → a.eval g x := by
  unfold Gate.eval
  split
  · exact And.imp (Wire.mono ok.1 prev) (Wire.mono ok.2 prev)
  · exact Or.imp (Wire.mono ok.1 prev) (Wire.mono ok.2 prev)

def failure (f g : Values X) (k : ℕ) (x : X) : Prop :=
  ∃ i < k, f i x ∧ ¬ g i x

theorem earlier {f g : Values X} {k : ℕ} {x : X} (ok : ¬ failure f g k x) :
    ∀ j < k, f j x → g j x := by
  intro j hj h
  by_contra hn
  exact ok ⟨j, hj, h, hn⟩

/-- Charge a node only for errors with no earlier error in the same direction. -/
theorem directed (law : Law X) (f g : Values X) (m : ℕ) (out : Wire X)
    (ok : out.before m) (δ : ℚ)
    (budget : ∀ i < m, law.mass (fun x =>
      (∀ j < i, f j x → g j x) ∧ f i x ∧ ¬ g i x) ≤ δ) :
    law.mass (out.read f) ≤ law.mass (out.read g) + (m : ℚ) * δ := by
  have step : ∀ k ≤ m, law.mass (failure f g k) ≤ (k : ℚ) * δ := by
    intro k
    induction k with
    | zero =>
      intro _
      have bad : failure f g 0 = fun _ => False := by
        funext x
        simp [failure]
      simp [bad, law.empty]
    | succ k ih =>
      intro hk
      have lt : k < m := hk
      let P := fun x => (∀ j < k, f j x → g j x) ∧ f k x ∧ ¬ g k x
      have cover : ∀ x, failure f g (k+1) x → failure f g k x ∨ P x := by
        intro x fail
        by_cases old : failure f g k x
        · exact Or.inl old
        obtain ⟨i, hi, h, hn⟩ := fail
        have eq : i = k := by
          by_contra ne
          exact old ⟨i, by omega, h, hn⟩
        subst i
        exact Or.inr ⟨earlier old, h, hn⟩
      calc
        _ ≤ _ := law.mono cover
        _ ≤ _ := law.union (failure f g k) P
        _ ≤ (k : ℚ) * δ + δ := add_le_add (ih lt.le) (budget k lt)
        _ = _ := by rw [Nat.cast_succ, add_mul, one_mul]
  have cover : ∀ x, out.read f x → out.read g x ∨ failure f g m x := by
    intro x h
    by_cases bad : failure f g m x
    · exact Or.inr bad
    exact Or.inl (Wire.mono ok (earlier bad) h)
  exact (law.mono cover).trans ((law.union _ _).trans (add_le_add le_rfl (step m le_rfl)))

/-- Only local DNF replacement estimates and a single-term bound are assumed.
In particular the final DNF need not accept a large share of negative inputs. -/
theorem shortTerm {ι : Type} (Y Z : Law (Finset ι))
    (op : ℕ → Gate (Finset ι)) (truth approx : Values (Finset ι))
    (m w : ℕ) (out : Wire (Finset ι))
    (sorted : ∀ i < m, (op i).before i) (done : out.before m)
    (correct : ∀ i < m, ∀ x, truth i x ↔ (op i).eval truth x)
    (terms : Set (Finset ι))
    (dnf : ∀ x, out.read approx x ↔ ∃ T ∈ terms, T ⊆ x)
    (width : ∀ T ∈ terms, T.card < w)
    (loss gain τ : ℚ)
    (lossBound : ∀ i < m,
      Y.mass (fun x => (op i).eval approx x ∧ ¬ approx i x) ≤ loss)
    (gainBound : ∀ i < m,
      Z.mass (fun x => approx i x ∧ ¬ (op i).eval approx x) ≤ gain)
    (positive : (m : ℚ) * loss < Y.mass (out.read truth))
    (negative : Z.mass (out.read truth) + (m : ℚ) * gain < τ)
    (short : ∀ T : Finset ι, T.card < w → τ ≤ Z.mass (fun x => T ⊆ x)) :
    False := by
  have yl := directed Y truth approx m out done loss (by
    intro i hi
    apply le_trans _ (lossBound i hi)
    apply Y.mono
    rintro x ⟨prev, pos, no⟩
    exact ⟨Gate.mono (sorted i hi) prev ((correct i hi x).mp pos), no⟩)
  have zg := directed Z approx truth m out done gain (by
    intro i hi
    apply le_trans _ (gainBound i hi)
    apply Z.mono
    rintro x ⟨prev, pos, no⟩
    exact ⟨pos, fun h => no ((correct i hi x).mpr (Gate.mono (sorted i hi) prev h))⟩)
  have accepts : ∃ x, out.read approx x := by
    by_contra no
    have zero : Y.mass (out.read approx) ≤ 0 := by
      rw [← Y.empty]
      exact Y.mono fun x h => no ⟨x, h⟩
    linarith only [positive, yl, zero]
  obtain ⟨x, hx⟩ := accepts
  obtain ⟨T, ht, _⟩ := (dnf x).mp hx
  have contained : Z.mass (fun z => T ⊆ z) ≤ Z.mass (out.read approx) :=
    Z.mono fun z h => (dnf z).mpr ⟨T, ht, h⟩
  exact (not_lt_of_ge ((short T (width T ht)).trans (contained.trans zg))) negative

#print axioms directed
#print axioms shortTerm

end RankSource
