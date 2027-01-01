import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Sets

/- Weakly order-preserving diagrams. In the application H is the test
   poset and P is a cone poset. Upper sets and lower sets are equinumerous.
   The chain partition, antichain and flag extension are explicit inputs. -/
namespace ConeCounts
open scoped Classical
open Fintype

abbrev Maps (H P : Type) [PartialOrder H] [PartialOrder P] :=
  {f : H → P // Monotone f}

variable {H P U V : Type} [PartialOrder H] [PartialOrder P] [PartialOrder U] [PartialOrder V]
  [Fintype H] [Fintype P] [Fintype U] [Fintype V]

/-- The two carrier maps need only be monotone and jointly injective. -/
theorem carriers (l : P → U) (r : P → V) (hl : Monotone l) (hr : Monotone r)
    (joint : ∀ a b, l a = l b → r a = r b → a = b) :
    card (Maps H P) ≤ card (Maps H U) * card (Maps H V) := by
  let pair : Maps H P → Maps H U × Maps H V := fun f =>
    (⟨l ∘ f.val, hl.comp f.property⟩, ⟨r ∘ f.val, hr.comp f.property⟩)
  rw [← Fintype.card_prod]
  apply card_le_of_injective pair
  intro f g h
  exact Subtype.ext (funext fun x => joint _ _
    (congrArg (fun z => z.1.val x) h) (congrArg (fun z => z.2.val x) h))

variable {B A : Type} [Fintype B] [Fintype A]

/-- One upper set per original row. -/
theorem rows (label : P → B → Prop) (mono : ∀ b, Monotone fun p => label p b)
    (sep : Function.Injective label) :
    card (Maps H P) ≤ card (Maps H Prop) ^ card B := by
  let code : Maps H P → B → Maps H Prop := fun f b =>
    ⟨fun x => label (f.val x) b, (mono b).comp f.property⟩
  rw [← Fintype.card_fun]
  apply card_le_of_injective code
  intro f g h
  exact Subtype.ext (funext fun x => sep (funext fun b =>
    congrArg (fun z => (z b).val x) h))

/-- Restricting upper sets to an antichain gives every subset. -/
theorem antichain (pick : B → H) (anti : ∀ i j, pick i ≤ pick j → i = j) :
    2 ^ card B ≤ card (Maps H Prop) := by
  let code : (B → Prop) → Maps H Prop := fun s =>
    ⟨fun x => ∃ i, s i ∧ pick i ≤ x, by
      intro x y hxy
      rintro ⟨i, hi, h⟩
      exact ⟨i, hi, h.trans hxy⟩⟩
  have recovers (s : B → Prop) (i : B) : (code s).val (pick i) ↔ s i := by
    constructor
    · rintro ⟨j, hj, h⟩
      exact (anti j i h) ▸ hj
    · exact fun h => ⟨i, h, le_rfl⟩
  have inj : Function.Injective code := by
    intro s t h
    funext i
    rw [← propext (recovers s i), ← propext (recovers t i), h]
  simpa only [Fintype.card_fun, Fintype.card_prop] using card_le_of_injective code inj

/-- A partition into chains and a catalogue of flags covering every chain
    in the target give a single code for all weak diagrams. -/
theorem flags (tag : H → B) (chain : ∀ x y, tag x = tag y → x ≤ y ∨ y ≤ x)
    (d : ℕ) (rank : P → ℕ) (mono : Monotone rank) (bound : ∀ p, rank p ≤ d)
    (flag : A → ℕ → P)
    (extendsChain : ∀ S : Set P, (∀ x ∈ S, ∀ y ∈ S, x ≤ y ∨ y ≤ x) →
      ∃ a, ∀ p ∈ S, flag a (rank p) = p) :
    card (Maps H P) ≤ card (Maps H Prop) ^ d * card A ^ card B := by
  have cover (f : Maps H P) (b : B) : ∃ a, ∀ x, tag x = b →
      flag a (rank (f.val x)) = f.val x := by
    let S := f.val '' {x | tag x = b}
    have h : ∀ p ∈ S, ∀ q ∈ S, p ≤ q ∨ q ≤ p := by
      rintro _ ⟨x, hx, rfl⟩ _ ⟨y, hy, rfl⟩
      exact (chain x y (Eq.trans hx (Eq.symm hy))).imp
        (fun hxy => f.property hxy) (fun hyx => f.property hyx)
    obtain ⟨a, ha⟩ := extendsChain S h
    exact ⟨a, fun x hx => ha _ ⟨x, hx, rfl⟩⟩
  let cuts : Maps H P → Fin d → Maps H Prop := fun f i =>
    ⟨fun x => i.val < rank (f.val x), fun _ _ hxy h => lt_of_lt_of_le h (mono (f.property hxy))⟩
  let code : Maps H P → (Fin d → Maps H Prop) × (B → A) :=
    fun f => (cuts f, fun b => (cover f b).choose)
  have recover (f : Maps H P) (x : H) :
      flag ((code f).2 (tag x)) (rank (f.val x)) = f.val x :=
    (cover f (tag x)).choose_spec x rfl
  have inj : Function.Injective code := by
    intro f g h
    apply Subtype.ext
    funext x
    have cutEq (i : Fin d) : i.val < rank (f.val x) ↔ i.val < rank (g.val x) :=
      iff_of_eq (congrArg (fun z => (z.1 i).val x) h)
    have he : rank (f.val x) = rank (g.val x) := by
      rcases lt_trichotomy (rank (f.val x)) (rank (g.val x)) with hlt | hEq | hgt
      · exact False.elim ((lt_irrefl _) ((cutEq ⟨_, hlt.trans_le (bound _)⟩).mpr hlt))
      · exact hEq
      · exact False.elim ((lt_irrefl _) ((cutEq ⟨_, hgt.trans_le (bound _)⟩).mp hgt))
    calc
      f.val x = _ := (recover f x).symm
      _ = flag ((code g).2 (tag x)) (rank (g.val x)) := by rw [h, he]
      _ = g.val x := recover g x
  simpa only [Fintype.card_prod, Fintype.card_fun, Fintype.card_fin] using
    card_le_of_injective code inj

#print axioms carriers
#print axioms rows
#print axioms antichain
#print axioms flags

end ConeCounts
