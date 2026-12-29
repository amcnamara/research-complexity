import Mathlib.Data.Fintype.Basic
import Mathlib.Data.Finset.Card

/-! A cut in a mutual graph. An exit is named by its inside tail.
An entry is named by its inside head. These names determine the whole edge. -/

namespace EndpointCut
open Finset
open scoped Classical
noncomputable section

variable {V : Type}

def Endpoint (S P : V → V) (x : V) : Prop :=
  (P (S x) = x ∧ S (P x) ≠ x) ∨ (S (P x) = x ∧ P (S x) ≠ x)

structure Cut (V : Type) where
  S : V → V
  P : V → V
  A : V → Prop
  f : V → V
  g : V → V
  exit : ∀ x, A x → P (S x) = x → ¬A (S x) →
    A (f x) ∧ S (P (f x)) = f x ∧ ¬A (P (f x)) ∧ g (f x) = x
  entry : ∀ y, A y → S (P y) = y → ¬A (P y) →
    A (g y) ∧ P (S (g y)) = g y ∧ ¬A (S (g y)) ∧ f (g y) = y

namespace Cut
variable (c : Cut V)

def Out (x : V) := c.A x ∧ c.P (c.S x) = x
def Inc (x : V) := c.A x ∧ c.S (c.P x) = x

def forward (x : V) :=
  if c.Out x then (if c.A (c.S x) then c.S x else c.f x) else x

def backward (x : V) :=
  if c.Inc x then (if c.A (c.P x) then c.P x else c.g x) else x

theorem send (x : V) (h : c.Out x) :
    c.Inc (c.forward x) ∧ c.backward (c.forward x) = x := by
  rw [forward, if_pos h]
  by_cases he : c.A (c.S x)
  · have hi : c.Inc (c.S x) := ⟨he, by rw [h.2]⟩
    rw [if_pos he, backward, if_pos hi, h.2, if_pos h.1]
    exact ⟨hi, rfl⟩
  · have ⟨a, b, d, e⟩ := c.exit x h.1 h.2 he
    have hi : c.Inc (c.f x) := ⟨a, b⟩
    rw [if_neg he, backward, if_pos hi, if_neg d]
    exact ⟨hi, e⟩

theorem receive (y : V) (h : c.Inc y) :
    c.Out (c.backward y) ∧ c.forward (c.backward y) = y := by
  rw [backward, if_pos h]
  by_cases he : c.A (c.P y)
  · have ho : c.Out (c.P y) := ⟨he, by rw [h.2]⟩
    rw [if_pos he, forward, if_pos ho, h.2, if_pos h.1]
    exact ⟨ho, rfl⟩
  · have ⟨a, b, d, e⟩ := c.entry y h.1 h.2 he
    have ho : c.Out (c.g y) := ⟨a, b⟩
    rw [if_neg he, forward, if_pos ho, if_neg d]
    exact ⟨ho, e⟩

theorem source (x : V) (ho : c.Out x) (hi : ¬c.Inc x) :
    c.backward x = x ∧ c.forward x ≠ x ∧ c.backward (c.forward x) = x := by
  have pair := c.send x ho
  exact ⟨by rw [backward, if_neg hi], fun he => hi (he ▸ pair.1), pair.2⟩

theorem endpoints (x : V) :
    Endpoint c.forward c.backward x ↔ c.A x ∧ Endpoint c.S c.P x := by
  have ex : Endpoint c.forward c.backward x ↔
      (c.Out x ∧ ¬c.Inc x) ∨ (c.Inc x ∧ ¬c.Out x) := by
    by_cases ho : c.Out x
    · by_cases hi : c.Inc x
      · simp [Endpoint, (c.send x ho).2, (c.receive x hi).2, ho, hi]
      · obtain ⟨p, s, b⟩ := c.source x ho hi
        simp [Endpoint, ho, hi, b, p, s]
    · have hs : c.forward x = x := by rw [forward, if_neg ho]
      by_cases hi : c.Inc x
      · have pair := c.receive x hi
        have hp : c.backward x ≠ x := fun he => ho (he ▸ pair.1)
        simp [Endpoint, ho, hi, pair.2, hs, hp]
      · have hp : c.backward x = x := by rw [backward, if_neg hi]
        simp [Endpoint, ho, hi, hs, hp]
  rw [ex]
  by_cases h : c.A x <;> simp [Out, Inc, Endpoint, h]

end Cut

variable [Fintype V] [DecidableEq V]

def allEnds (S P : V → V) := univ.filter (Endpoint S P)

/-- As in the earlier multiplicity count, biject the two incidence sets. -/
theorem evenEnds (S P : V → V) : ∃ k, (allEnds S P).card = 2 * k := by
  let a := univ.filter fun x => P (S x) = x
  let b := univ.filter fun x => S (P x) = x
  have eq : a.card = b.card := by
    apply card_bij' (fun x _ => S x) (fun x _ => P x)
    · intro x hx
      simp [b, (mem_filter.mp hx).2]
    · intro y hy
      simp [a, (mem_filter.mp hy).2]
    · exact fun _ hx => (mem_filter.mp hx).2
    · exact fun _ hy => (mem_filter.mp hy).2
  have dec : allEnds S P = (a \ b) ∪ (b \ a) := by
    ext v
    simp [allEnds, a, b, Endpoint]
  have dis : Disjoint (a \ b) (b \ a) := by
    exact disjoint_left.mpr fun {_} h g => (mem_sdiff.mp h).2 (mem_sdiff.mp g).1
  have ha := card_sdiff_add_card_inter a b
  have hb := card_sdiff_add_card_inter b a
  rw [inter_comm] at hb
  refine ⟨(a \ b).card, ?_⟩
  rw [dec, card_union_of_disjoint dis]
  omega

theorem one (c : Cut V) (s : V) (keep : c.A s) (p : c.P s = s)
    (sne : c.S s ≠ s) (back : c.P (c.S s) = s)
    (four : (allEnds c.S c.P).card = 4)
    (outside : ∃ x, Endpoint c.S c.P x ∧ ¬c.A x) :
    ((allEnds c.forward c.backward).erase s).card = 1 := by
  have mem (S P : V → V) (x : V) : x ∈ allEnds S P ↔ Endpoint S P x := by
    simp [allEnds]
  have h : s ∈ allEnds c.forward c.backward :=
    (mem _ _ _).mpr ((c.endpoints s).mpr ⟨keep, .inl ⟨back, by rw [p]; exact sne⟩⟩)
  have sub : allEnds c.forward c.backward ⊂ allEnds c.S c.P := by
    constructor
    · intro x hx
      exact (mem _ _ _).mpr ((c.endpoints x).mp ((mem _ _ _).mp hx)).2
    · obtain ⟨x, hx, ha⟩ := outside
      intro bad
      exact ha ((c.endpoints x).mp ((mem _ _ _).mp (bad ((mem _ _ _).mpr hx)))).1
  have lt := card_lt_card sub
  obtain ⟨k, hk⟩ := evenEnds c.forward c.backward
  have erase := card_erase_add_one h
  omega

#print axioms Cut.send
#print axioms Cut.receive
#print axioms Cut.source
#print axioms Cut.endpoints
#print axioms evenEnds
#print axioms one
end
end EndpointCut
