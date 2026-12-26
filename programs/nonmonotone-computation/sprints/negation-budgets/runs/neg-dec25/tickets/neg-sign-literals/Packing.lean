import Std

/-!
  Work on the section b = 0. An accepted word is exactly the incidence
  vector of an admissible letter assignment. Block counts, the existence
  of a clean layout, and construction of the verifier DAG are external.
-/
namespace LiteralPacking

inductive Letter | skip | zero | one deriving DecidableEq
open Letter

def pin : Letter → Fin 6 → Prop
  | skip, a => a = 0 ∨ a = 1 ∨ a = 2
  | zero, a => a = 0 ∨ a = 3 ∨ a = 4
  | one,  a => a = 1 ∨ a = 3 ∨ a = 5

instance (l : Letter) (a : Fin 6) : Decidable (pin l a) := by
  cases l <;> unfold pin <;> infer_instance

theorem unique (a b : Letter) (p : Fin 6)
    (h : ∀ i, pin a i → pin b i ∨ i = p) : a = b := by
  have check : ∀ j : Fin 6, (∀ i, pin a i → pin b i ∨ i = j) → a = b := by
    cases a <;> cases b <;> decide
  exact check p h

def upper {D : Type} (adm : (D → Letter) → Prop)
    (mark word : D → Fin 6 → Prop) : Prop :=
  ∃ l, adm l ∧ (∀ d i, pin (l d) i → word d i) ∧
    (∀ d i, mark d i → word d i → pin (l d) i)

theorem markedDrop {D : Type} (adm : (D → Letter) → Prop)
    (mark : D → Fin 6 → Prop) (d : D) (p : Fin 6)
    (hd : mark d p) (l : D → Letter) (ok : adm l) (hole : ¬ pin (l d) p) :
    upper adm mark (fun e => pin (l e)) ∧
    ¬ upper adm mark (fun e i => pin (l e) i ∨ (e = d ∧ i = p)) := by
  refine ⟨⟨l, ok, fun _ _ a => a, fun _ _ _ a => a⟩, ?_⟩
  rintro ⟨a, _, sub, fixed⟩
  have eq := unique (a d) (l d) p (fun i h => (sub d i h).imp_right And.right)
  have bit := fixed d p hd (.inr ⟨rfl,rfl⟩)
  exact hole (eq ▸ bit)

abbrev Slot (I W K : Type) := Sum (Sum I W) K
def sym (b : Bool) := if b then one else zero
def read (a : Letter) := decide (a = one)

variable {I W K : Type}

def pack (z : I → Bool) (w : W → Bool) : Slot I W K → Letter
  | .inl (.inl i) => sym (z i)
  | .inl (.inr j) => sym (w j)
  | .inr _ => skip

def both (b : Bool) (i : Fin 6) := pin zero i ∨ (b = true ∧ pin one i)
def project (z : I → Bool) : Slot I W K → Fin 6 → Prop
  | .inl (.inl i) => both (z i)
  | .inl (.inr _) => both true
  | .inr _ => pin skip

theorem unpack (a : Letter) (b : Bool)
    (ok : ∀ i, pin a i → both b i) :
    a = sym (read a) ∧ (read a = true → b = true) := by
  have h := ok 2
  have g := ok 5
  cases a <;> cases b <;> simp_all [pin, both, sym, read]

def sub (y z : I → Bool) := ∀ i, y i = true → z i = true

theorem projection (adm : (Slot I W K → Letter) → Prop)
    (mark : Slot I W K → Fin 6 → Prop) (clean : ∀ j i, ¬ mark (.inl j) i)
    (V : (I → Bool) → (W → Bool) → Prop)
    (agree : ∀ y w, adm (pack y w) ↔ V y w)
    (up : ∀ y z, sub y z → (∃ w, V y w) → ∃ w, V z w)
    (z : I → Bool) : upper adm mark (project z) ↔ ∃ w, V z w := by
  constructor
  · rintro ⟨a, good, fits, _⟩
    let y := fun i => read (a (.inl (.inl i)))
    let w := fun j => read (a (.inl (.inr j)))
    have left := fun i => unpack _ (z i) (fits (.inl (.inl i)))
    have right := fun j => unpack _ true (fits (.inl (.inr j)))
    have eq : a = pack y w := by
      funext d
      rcases d with (i | j) | k
      · exact (left i).1
      · exact (right j).1
      · exact unique _ skip 0 fun i h => .inl (fits (.inr k) i h)
    rw [eq] at good
    exact up y z (fun i => (left i).2) ⟨w, (agree y w).mp good⟩
  · rintro ⟨w, h⟩
    refine ⟨pack z w, (agree z w).mpr h, ?_, ?_⟩
    · intro d p
      rcases d with (i | j) | k
      · cases e : z i <;> simp [pack, project, e, sym, both] <;> first | exact Or.inl | exact Or.inr
      · cases e : w j <;> simp [pack, project, e, sym, both] <;> first | exact Or.inl | exact Or.inr
      · exact fun h' => h'
    · intro d i h'
      cases d with
      | inl j => exact (clean j i h').elim
      | inr _ => exact fun e => e

#print axioms markedDrop
#print axioms projection

end LiteralPacking
