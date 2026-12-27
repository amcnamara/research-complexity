import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.List.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Finset.Sort
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi

/-!
A tag is evaluated at the saved payload parity. 'none' takes a live
symbol and 'some b' inserts b. The state can include all simulated
and auxiliary work contents. 'step' advances from one fresh request
to the next on the bit actually supplied.
-/
namespace LiveCopy

abbrev Word := List Bool
abbrev Tag := Option Bool

def expand : List Tag → Word → Option Word
  | [], [] => some []
  | [], _ :: _ => none
  | none :: _, [] => none
  | none :: t, b :: s => (List.cons b) <$> expand t s
  | some b :: t, s => (List.cons b) <$> expand t s

variable {S : Type} (ask : S → Tag) (step : S → Bool → S)

/-- Includes agreement at the first permanent marker request. -/
def agrees : S → List Tag → Word → Prop
  | q, [], [] => ask q = none
  | q, i :: t, b :: v => ask q = i ∧ agrees (step q b) t v
  | _, _, _ => False

/-- A completed interaction. No reference to the correct schedule is made. -/
def supplies : S → Word → Word → Prop
  | q, s, [] => ask q = none ∧ s = []
  | q, s, b :: v =>
    match ask q with
    | some d => d = b ∧ supplies (step q b) s v
    | none => ∃ u, s = b :: u ∧ supplies (step q b) u v

theorem exact_feed (q : S) (t : List Tag) (s v : Word) (h : agrees ask step q t v) :
    supplies ask step q s v ↔ expand t s = some v := by
  induction t generalizing q s v with
  | nil =>
    cases v with
    | nil =>
      simp only [agrees] at h
      cases s <;> simp [supplies, expand, h]
    | cons => simp [agrees] at h
  | cons i t ih =>
    cases v with
    | nil => simp [agrees] at h
    | cons b v =>
      simp only [agrees] at h
      have tail := fun u => ih (step q b) u v h.2
      cases i with
      | none =>
        cases s <;> simp [supplies, h.1, expand, tail, Option.map_eq_some_iff, and_comm]
      | some d =>
        simp [supplies, h.1, expand, tail, Option.map_eq_some_iff, and_comm]

def sparse (v : Word) : Prop := v.count true ≤ 5

/-- Honesty only on sparse positive source traces suffices in both
directions, even for arbitrary malformed real suffixes. -/
theorem live_transfer (q : S) (t : List Tag) (s : Word) (accept : Word → Prop)
    (honest : ∀ v, accept v → sparse v → agrees ask step q t v)
    (small : ∀ v, expand t s = some v → accept v → sparse v) :
    (∃ v, accept v ∧ sparse v ∧ supplies ask step q s v) ↔
      ∃ v, accept v ∧ expand t s = some v := by
  constructor
  · rintro ⟨v, yes, few, trace⟩
    exact ⟨v, yes, (exact_feed ask step q t s v (honest v yes few)).mp trace⟩
  · rintro ⟨v, yes, enc⟩
    have few := small v enc yes
    exact ⟨v, yes, few, (exact_feed ask step q t s v (honest v yes few)).mpr enc⟩

/-- Which labels can be printed at a given local key? Events index
only pre-read requests on the tested positives. -/
theorem local_map {E K : Type} (key : E → K) (label : E → Tag) :
    (∃ f : K → Tag, ∀ e, f (key e) = label e) ↔
      ∀ e e', key e = key e' → label e = label e' := by
  classical
  constructor
  · rintro ⟨f, hf⟩ e e' h
    rw [← hf e, ← hf e', h]
  · intro h
    refine ⟨fun k => if p : ∃ e, key e = k then label p.choose else none, ?_⟩
    intro e
    have p : ∃ d, key d = key e := ⟨e, rfl⟩
    simp only [dif_pos p]
    exact h _ _ p.choose_spec

/- The weakly increasing input cursors from the two-boundary record. -/
open scoped Classical
open Fintype

abbrev Cursors (n l : ℕ) := {f : Fin l → Fin (n+1) // Monotone f}

variable {n l : ℕ}

def shifted (x : Cursors n l) (i : Fin l) : Fin (n+l) :=
  ⟨(x.val i).val + i.val, by have := (x.val i).isLt; omega⟩

lemma increasing (x : Cursors n l) : StrictMono (shifted x) := by
  intro i j hij
  exact Nat.add_lt_add_of_le_of_lt (x.property hij.le) hij

noncomputable def marks (x : Cursors n l) :
    {s : Finset (Fin (n+l)) // s.card = l} :=
  ⟨Finset.univ.image (shifted x), by
    rw [Finset.card_image_of_injective _ (increasing x).injective]
    simp⟩

lemma marks_inj : Function.Injective (@marks n l) := by
  intro x y h
  have h' := congrArg Subtype.val h
  have equal : shifted x = shifted y := by
    apply (increasing x).range_inj (increasing y) |>.mp
    have he := congrArg (fun s : Finset (Fin (n+l)) => (↑s : Set (Fin (n+l)))) h'
    simpa [marks] using he
  apply Subtype.ext
  funext i
  exact Fin.ext (Nat.add_right_cancel (congrArg Fin.val (congrFun equal i)))

theorem cursor_count (n l : ℕ) :
    card (Cursors n l) ≤ (n+l).choose l := by
  simpa only [card_finset_len, card_fin] using card_le_of_injective (@marks n l) marks_inj

abbrev Returns (n r Q : ℕ) :=
  Σ l : Fin (r+1), (Fin l.val → Fin (2*Q)) × Cursors n l.val

/-- Equation (1) in cost.md, including variable numbers of returns. -/
theorem return_count (n r Q : ℕ) (hQ : 0 < Q) :
    card (Returns n r Q) ≤ (r+1) * ((2*Q)^r * (n+r).choose r) := by
  unfold Returns
  rw [card_sigma]
  have h (i : Fin (r+1)) : (n+i.val).choose i.val ≤ (n+r).choose r := by
    rw [← Nat.choose_symm_add, ← Nat.choose_symm_add (a := n) (b := r)]
    exact Nat.choose_le_choose n (by omega)
  calc
    _ ≤ ∑ _ : Fin (r+1), (2*Q)^r * (n+r).choose r := by
      refine Finset.sum_le_sum fun i _ => ?_
      rw [card_prod, card_fun, card_fin, card_fin]
      exact Nat.mul_le_mul (Nat.pow_le_pow_right (by omega) (by omega))
        ((cursor_count n i.val).trans (h i))
    _ = _ := by simp

#print axioms cursor_count
#print axioms return_count
#print axioms exact_feed
#print axioms live_transfer
#print axioms local_map

end LiveCopy
