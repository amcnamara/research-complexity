import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Card

/- Correctness of the first, signed-count stage of the shifted test.
   Options and codes are semantic predicates. Their finite positive gates
   and the size of the families are accounted for in review.md. -/
namespace Slack
open Finset
variable {I B : Type}

abbrev Word (I B : Type) := I → Finset B
abbrev Permissions (I B : Type) := I → Finset B → Prop
abbrev Signals (I B : Type) := I → B → Bool → Prop

def allowed (x : Word I B) (p : I → ℕ) : Permissions I B :=
  fun i u => u ⊆ x i ∧ u.card = p i

def valid (o : Permissions I B) (w : Word I B) := ∀ i, o i (w i)

def signs (w : Word I B) : Signals I B := fun i a v => (a ∈ w i ↔ v = true)

def signals (good : Word I B → Prop) : Signals I B :=
  fun i a v => ∃ w, good w ∧ signs w i a v

def run (eval : Signals I B → Prop) (good : Word I B → Prop) :=
  (∃ w, good w) ∧ eval (signals good)

/-- If a checksum selects one tuple, both signals of every bit are exact. -/
theorem singleton (eval : Signals I B → Prop) (F : Word I B → Prop)
    (honest : ∀ w, eval (signs w) ↔ F w)
    (good : Word I B → Prop) (w : Word I B) (hw : good w)
    (uniq : ∀ y, good y → y = w) : run eval good ↔ F w := by
  have h : signals good = signs w := by
    funext i a v
    apply propext
    constructor
    · rintro ⟨y, hy, sy⟩
      rwa [uniq y hy] at sy
    · exact fun s => ⟨w, hw, s⟩
  unfold run
  rw [h, honest]
  exact and_iff_right ⟨w, hw⟩

variable {M T : Type} (code : M → Word I B → T) (eval : Signals I B → Prop)

/-- AND over maps, OR over checksum words, guarded against empty support. -/
def test (o : Permissions I B) :=
  ∀ f, ∃ t, run eval (fun w => valid o w ∧ code f w = t)

theorem positive
    (mono : ∀ r s : Signals I B, (∀ i a v, r i a v → s i a v) → eval r → eval s)
    {o p : Permissions I B} (inc : ∀ i u, o i u → p i u) :
    test code eval o → test code eval p := by
  intro pass f
  obtain ⟨t, ⟨w, hw, ht⟩, yes⟩ := pass f
  refine ⟨t, ⟨w, (fun i => inc i _ (hw i)), ht⟩, mono _ _ ?_ yes⟩
  rintro i a v ⟨z, ⟨hz, eq⟩, sz⟩
  exact ⟨z, ⟨(fun j => inc j _ (hz j)), eq⟩, sz⟩

variable (F : Word I B → Prop) (honest : ∀ w, eval (signs w) ↔ F w)
include honest in
theorem yes (x : Word I B) (yesX : F x) :
    test code eval (allowed x fun i => (x i).card) := by
  intro f
  refine ⟨code f x, ?_⟩
  apply (singleton eval F honest _ x ⟨fun _ => ⟨Subset.rfl, rfl⟩, rfl⟩ ?_).mpr yesX
  intro y hy
  funext i
  exact eq_of_subset_of_card_le (hy.1 i).1 (hy.1 i).2.ge

include honest in
theorem no (x : Word I B) (p : I → ℕ) (noX : ¬F x)
    (inc : ∀ y z, (∀ i, y i ⊆ z i) → F y → F z)
    (f : M) (one : ∀ y z, valid (allowed x p) y → valid (allowed x p) z →
      code f y = code f z → y = z) : ¬test code eval (allowed x p) := by
  intro pass
  obtain ⟨t, ok⟩ := pass f
  obtain ⟨w, hw⟩ := ok.1
  have single := singleton eval F honest (fun a => valid (allowed x p) a ∧ code f a = t)
    w hw (fun y h => one y w h.1 hw.1 (h.2.trans hw.2.symm))
  exact noX (inc w x (fun i => (hw.1 i).1) (single.mp ok))

section Checksum
variable [Fintype I]
variable {C G : Type} [DecidableEq C] [AddCommGroup G]

def ambiguous (x : Word I B) (p : I → ℕ) : Finset I :=
  univ.filter (fun i => p i < (x i).card)

theorem few (x : Word I B) (p : I → ℕ) :
    (ambiguous x p).card ≤ ∑ i, ((x i).card - p i) := by
  unfold ambiguous
  rw [card_filter]
  refine sum_le_sum fun i _ => ?_
  split <;> omega

theorem forced (x : Word I B) (p : I → ℕ) (y : Word I B)
    (hy : valid (allowed x p) y) {i : I} (hi : i ∉ ambiguous x p) :
    y i = x i := by
  have h : (x i).card ≤ p i := by simpa [ambiguous] using hi
  exact eq_of_subset_of_card_le (hy i).1 (h.trans (hy i).2.ge)

def checksum (enc : Finset B → G) (f : I → C) (y : Word I B) (c : C) :=
  ∑ i ∈ univ.filter (fun i => f i = c), enc (y i)

variable [DecidableEq I]

/-- Equal checksums force equality on all rows when the exceptional
    rows have different colors. There is no such condition on other rows. -/
theorem separate (enc : Finset B → G) (inj : Function.Injective enc)
    (x : Word I B) (p : I → ℕ) (f : I → C)
    (sep : ∀ i ∈ ambiguous x p, ∀ j ∈ ambiguous x p, f j = f i → j = i)
    (y z : Word I B) (hy : valid (allowed x p) y) (hz : valid (allowed x p) z)
    (he : checksum enc f y = checksum enc f z) : y = z := by
  funext i
  by_cases hi : i ∈ ambiguous x p
  · let s := univ.filter fun j => f j = f i
    have mem : i ∈ s := by simp [s]
    have cancel : ∑ j ∈ s.erase i, enc (y j) = ∑ j ∈ s.erase i, enc (z j) := by
      refine sum_congr rfl fun j hj => ?_
      obtain ⟨ne, hj⟩ := mem_erase.mp hj
      have fixed : j ∉ ambiguous x p :=
        fun a => ne (sep i hi j a (mem_filter.mp hj).2)
      rw [forced x p y hy fixed, forced x p z hz fixed]
    have eq : ∑ j ∈ s, enc (y j) = ∑ j ∈ s, enc (z j) := congrFun he (f i)
    rw [← add_sum_erase _ _ mem, ← add_sum_erase s (fun j => enc (z j)) mem, cancel] at eq
    exact inj (add_right_cancel eq)
  · exact (forced x p y hy hi).trans (forced x p z hz hi).symm

include honest in
/-- The separating row map in the rejection argument is selected in the
    proof. All maps were already present in the circuit. -/
theorem reject (enc : Finset B → G) (inj : Function.Injective enc)
    (maps : M → I → C) (d : ℕ)
    (cover : ∀ S : Finset I, S.card ≤ d → ∃ a,
        ∀ i ∈ S, ∀ j ∈ S, maps a j = maps a i → j = i)
    (inc : ∀ y z, (∀ i, y i ⊆ z i) → F y → F z)
    (x : Word I B) (p : I → ℕ) (noX : ¬F x)
    (loss : ∑ i, ((x i).card - p i) ≤ d) :
    ¬test (fun a => checksum enc (maps a)) eval (allowed x p) := by
  obtain ⟨a, sep⟩ := cover _ ((few x p).trans loss)
  exact no _ eval F honest x p noX inc a (separate enc inj x p (maps a) sep)

end Checksum

#print axioms singleton
#print axioms positive
#print axioms yes
#print axioms no
#print axioms few
#print axioms forced
#print axioms separate
#print axioms reject
end Slack
