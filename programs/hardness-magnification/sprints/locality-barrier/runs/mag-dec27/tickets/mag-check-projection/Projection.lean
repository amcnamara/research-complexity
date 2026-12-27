import Mathlib.Data.Fintype.Prod
import Mathlib.Algebra.Order.Ring.Nat
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Ring.Unbundled.Basic
import Mathlib.Data.Fintype.EquivFin

/-!
Finite checks for the two-stage projection construction.
P is a finite set of live words. The code is specified by its value,
with no algorithmic restriction on the one-bit queries.
-/

namespace ProjectionCheck
open Finset
open scoped Classical

variable {X V W K : Type*}

/-- p counts outcomes of one half of a draw. For each remaining draw
the target is shifted by a permutation. All counts are unnormalized. -/
theorem shiftedPairs [Fintype V] {T : Type*} [Fintype T]
    (p : V → ℕ) (shift : T → Equiv.Perm V) :
    (∑ t : T, ∑ x : V, p x * p (shift t x)) ≤
      Fintype.card T * ∑ x : V, p x ^ 2 := by
  have each (t : T) : (∑ x : V, p x * p (shift t x)) ≤ ∑ x : V, p x ^ 2 := by
    have h := Finset.sum_le_sum (s := (univ : Finset V))
      (fun x _ => two_mul_le_add_sq (p x) (p (shift t x)))
    simp only [mul_assoc, ← mul_sum, sum_add_distrib] at h
    have perm := Equiv.sum_comp (shift t) (fun x => p x ^ 2)
    change (∑ x : V, p (shift t x) ^ 2) = ∑ x : V, p x ^ 2 at perm
    rw [perm] at h
    omega
  simpa only [sum_const, card_univ, Nat.nsmul_eq_mul] using
    (Finset.sum_le_sum (s := (univ : Finset T)) (fun t _ => each t))

noncomputable def fiber (P : Finset X) (R : X → V) (r : V) : Finset X :=
  P.filter fun x => R x = r

/-- One set of short differences controls the largest live fiber.
The difference map needs only right cancellation. -/
theorem capacity [AddGroup X] (P U : Finset X) (R : X → V)
    (short : ∀ x ∈ P, ∀ y ∈ P, R x = R y → x - y ∈ U) (r : V) :
    (fiber P R r).card ≤ U.card := by
  by_cases h : (fiber P R r).Nonempty
  · obtain ⟨y, hy⟩ := h
    obtain ⟨yp, yr⟩ := mem_filter.mp hy
    apply card_le_card_of_injOn (fun x => x - y)
    · intro x hx
      obtain ⟨xp, xr⟩ := mem_filter.mp hx
      exact short x xp y yp (xr.trans yr.symm)
    · intro x _ z _ eq
      exact sub_left_injective eq
  · simp [not_nonempty_iff_eq_empty.mp h]

noncomputable def ordinal (P : Finset X) (R : X → V) (x : X) : ℕ :=
  if hx : x ∈ P then
    ((fiber P R (R x)).equivFin ⟨x, mem_filter.mpr ⟨hx, rfl⟩⟩).val
  else 0

private theorem ordinal_in (P : Finset X) (R : X → V) (r : V)
    (x : X) (h : x ∈ fiber P R r) :
    ordinal P R x = ((fiber P R r).equivFin ⟨x, h⟩).val := by
  obtain ⟨hx, eq⟩ := mem_filter.mp h
  subst r
  simp [ordinal, hx]

/-- A field of b bits suffices, even if one fiber fills it exactly.
Absence is indicated separately. -/
theorem ordinalFits (P : Finset X) (R : X → V) (b : ℕ)
    (size : ∀ r, (fiber P R r).card ≤ 2 ^ b) (x : X) :
    ordinal P R x < 2 ^ b := by
  by_cases h : x ∈ P
  · have hx : x ∈ fiber P R (R x) := mem_filter.mpr ⟨h, rfl⟩
    rw [ordinal_in P R (R x) x hx]
    exact lt_of_lt_of_le (Fin.isLt _) (size _)
  · simp [ordinal, h, Nat.two_pow_pos]

noncomputable def status (P : Set X) (x : X) : Option X :=
  if x ∈ P then some x else none

/-- Read the live word associated with a key or signal absence. -/
noncomputable def readKey (P : Set X) (key : X → K) (msg : K) : Option X :=
  if h : ∃ y ∈ P, key y = msg then some h.choose else none

private theorem read_exact (P : Set X) (key : X → K) (x : X)
    (separates : ∀ y ∈ P, key y = key x → y = x) :
    readKey P key (key x) = status P x := by
  unfold readKey status
  split
  next h =>
    have eq := separates _ h.choose_spec.1 h.choose_spec.2
    have hx : x ∈ P := eq ▸ h.choose_spec.1
    rw [if_pos hx, eq]
  next h =>
    have hx : x ∉ P := fun m => h ⟨x, m, rfl⟩
    rw [if_neg hx]

noncomputable def leaf (P : Finset X) (R : X → V) (F : V → W) (x : X) : W × Bool × ℕ :=
  (F (R x), decide (x ∈ P), ordinal P R x)

/-- Injectivity of F only on images of live words suffices on every input. -/
theorem leafExact (P : Finset X) (R : X → V) (F : V → W)
    (sep : Set.InjOn F (R '' (P : Set X))) (x : X) :
    readKey P (leaf P R F) (leaf P R F x) = status P x := by
  apply read_exact
  intro y hy eq
  change y ∈ P at hy
  have hx : x ∈ P := by
    have same := congrArg (fun z => z.2.1) eq
    simpa [leaf, hy] using same.symm
  have e : R y = R x := sep ⟨y, hy, rfl⟩ ⟨x, hx, rfl⟩ (congrArg Prod.fst eq)
  have ym : y ∈ fiber P R (R x) := mem_filter.mpr ⟨hy, e⟩
  have xm : x ∈ fiber P R (R x) := mem_filter.mpr ⟨hx, rfl⟩
  have ranks : ordinal P R y = ordinal P R x := congrArg (fun z => z.2.2) eq
  rw [ordinal_in P R _ y ym, ordinal_in P R _ x xm] at ranks
  exact congrArg Subtype.val ((fiber P R (R x)).equivFin.injective (Fin.ext ranks))

/-- Arbitrary arity and possibly different child spaces. The parent
relation need only imply validity of each child, with no converse. -/
theorem mergeExact {I : Type*} {A : I → Type*}
    (P : Set ((i : I) → A i)) (child : (i : I) → Set (A i))
    (restrict : ∀ y ∈ P, ∀ i, y i ∈ child i) (x : (i : I) → A i) :
    let key := fun y : (i : I) → A i => fun i => status (child i) (y i)
    readKey P key (key x) = status P x := by
  apply read_exact
  intro y hy eq
  funext i
  have same : status (child i) (y i) = status (child i) (x i) := congrFun eq i
  by_cases hx : x i ∈ child i
  · simpa [status, hx, restrict y hy i] using same
  · simp [status, hx, restrict y hy i] at same

#print axioms ProjectionCheck.shiftedPairs
#print axioms ProjectionCheck.capacity
#print axioms ProjectionCheck.ordinalFits
#print axioms ProjectionCheck.leafExact
#print axioms ProjectionCheck.mergeExact

section RetainedPins

/- A private tree gate has one parent pin, named by the gate itself.
Raw occurrences have arbitrary identifiers A. A bin with name v in V
has four later placements, some or all of which can be omitted. -/
inductive Pin (A G V : Type*) where
  | rawInput (occurrence : A)
  | parent (child : G)
  | placement (v : V) (slot : Fin 4)

inductive Driver (G R : Type*) where
  | raw
  | answer
  | privateGate (name : G)
  | outputGate (name : R)

variable {A G R : Type*}

/-- An attachment may be a raw singleton (none) or an ordinary root.
Equal output names allow a constant gate shared across arbitrary bins. -/
def driver (attach : V → Option R) : Pin A G V → Driver G R
  | .rawInput _ => .raw
  | .parent child => .privateGate child
  | .placement v _ => match attach v with
    | none => .raw
    | some r => .outputGate r

def charged (attach : V → Option R) (pins : Finset (Pin A G V)) (p : Pin A G V) : Prop :=
  match driver attach p with
  | .raw => False
  | .answer => True
  | _ => ∃ q ∈ pins, q ≠ p ∧ driver attach q = driver attach p

/-- Count *every* use of a reused driver in the retained pin set.
No assumption is needed on the frequency of an output name. -/
theorem pinBound [Fintype V] (attach : V → Option R) (pins : Finset (Pin A G V)) :
    (pins.filter (charged attach pins)).card ≤ 4 * Fintype.card V := by
  let mk (z : V × Fin 4) : Pin A G V := .placement z.1 z.2
  have sub : pins.filter (charged attach pins) ⊆ univ.image mk := by
    intro p hp
    have claim := (mem_filter.mp hp).2
    cases p with
    | rawInput x => exact (show False from claim).elim
    | parent g =>
      obtain ⟨q, _, ne, eq⟩ := claim
      cases q with
      | rawInput _ => cases eq
      | parent h =>
        have e : h = g := by simpa [driver] using eq
        exact (ne (by rw [e])).elim
      | placement v _ =>
        cases e : attach v <;> simp [driver, e] at eq
    | placement v j => exact mem_image.mpr ⟨(v, j), mem_univ _, rfl⟩
  exact (card_le_card sub).trans (card_image_le.trans (by simp [Nat.mul_comm]))

#print axioms ProjectionCheck.pinBound

end RetainedPins
end ProjectionCheck
