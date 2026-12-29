import Mathlib.Data.Fintype.Card

namespace PrintedPadding
variable {X Y : Type} (s : X) (z : Y) (S P : X → X) (F : Y → Y)

def nextV (v : X × Y) : X × Y := (S v.1, F v.2)
def prevV (v : X × Y) : X × Y := (P v.1, z)

theorem source (hz : F z = z) (h : P s = s ∧ S s ≠ s ∧ P (S s) = s) :
    prevV z P (s,z) = (s,z) ∧ nextV S F (s,z) ≠ (s,z) ∧
    prevV z P (nextV S F (s,z)) = (s,z) := by
  simp [prevV, nextV, hz, h.1, h.2.1, h.2.2]

theorem edge (hz : F z = z) (v w : X × Y) :
    nextV S F v = w ∧ prevV z P w = v ↔
      (S v.1 = w.1 ∧ P w.1 = v.1) ∧ v.2 = z ∧ w.2 = z := by
  rcases v with ⟨x,y⟩
  rcases w with ⟨a,b⟩
  by_cases e : y = z
  · subst y
    simp [prevV, nextV, hz, eq_comm (a := z), and_assoc, and_comm, and_left_comm]
  · simp [prevV, nextV, e, Ne.symm e]

theorem endpoint (hz : F z = z) (v : X × Y) :
    ((prevV z P (nextV S F v) = v) ≠ (nextV S F (prevV z P v) = v)) ↔
      ((P (S v.1) = v.1) ≠ (S (P v.1) = v.1)) ∧ v.2 = z := by
  rcases v with ⟨x,y⟩
  by_cases h : y = z
  · simp [prevV, nextV, hz, h]
  · simp [prevV, nextV, hz, h, Ne.symm h]

#print axioms source
#print axioms edge
#print axioms endpoint
end PrintedPadding

/- Each physical gate has a fixed syntax tree after following input references.
   We never charge for the size of this unfolded tree. A chain is written in
   reverse order so an additional singleton is prepended. -/
namespace GateAddress

inductive Tree where
  | raw (i : ℕ)
  | other
  | neg (child : Tree)
  | both (l r : Tree)

variable (pivot : ℕ)

def combine : List ℕ → List ℕ → List ℕ
  | [i], [j] => if i = pivot then [j,i] else [i,j]
  | [i], j::k::rest => i::j::k::rest
  | j::k::rest, [i] => i::j::k::rest
  | _, _ => []

def parse : Tree → List ℕ
  | .raw i => [i]
  | .other => []
  | .neg child => parse child
  | .both l r => combine pivot (parse l) (parse r)

/-- The active-pair rule (including a possible chain of outer negations)
    only allows these derivations. -/
inductive Emits (pivot : ℕ) : Tree → List ℕ → Prop where
  | leaf (i : ℕ) : Emits pivot (.raw i) [i]
  | sign {t u} (h : Emits pivot t u) : Emits pivot (.neg t) u
  | advance {l r p i} (h : Emits pivot l p) (leaf : Emits pivot r [i])
      (nonempty : p ≠ []) (one : ∀ a, p = [a] → a = pivot) (different : i ≠ pivot) :
      Emits pivot (.both l r) (i :: p)
  | swap {l r p i} (h : Emits pivot l p) (leaf : Emits pivot r [i])
      (nonempty : p ≠ []) (one : ∀ a, p = [a] → a = pivot) (different : i ≠ pivot) :
      Emits pivot (.both r l) (i :: p)

theorem recover {t u} (h : Emits pivot t u) : parse pivot t = u := by
  induction h with
  | leaf => rfl
  | sign _ ih => exact ih
  | @advance l r p i _ _ hn ho hi ih il =>
    rw [parse, ih, il]
    match p with
    | [] => contradiction
    | [a] => simp [combine, ho a rfl]
    | _::_::_ => rfl
  | @swap l r p i _ _ hn ho hi ih il =>
    rw [parse, il, ih]
    match p with
    | [] => contradiction
    | [a] => simp [combine, hi]
    | _::_::_ => rfl

theorem physical {s : ℕ} (g : Fin s → Tree) (words : Finset (List ℕ))
    (h : ∀ w ∈ words, ∃ i, Emits pivot (g i) w) :
    words.card ≤ s := by
  have sub : words ⊆ Finset.univ.image (fun i => parse pivot (g i)) := by
    intro w hw
    obtain ⟨i, hi⟩ := h w hw
    exact Finset.mem_image.mpr ⟨i, Finset.mem_univ _, recover pivot hi⟩
  exact (Finset.card_le_card sub).trans (by simpa using
    (Finset.card_image_le (s := Finset.univ) (f := fun i => parse pivot (g i))))

#print axioms recover
#print axioms physical
end GateAddress
