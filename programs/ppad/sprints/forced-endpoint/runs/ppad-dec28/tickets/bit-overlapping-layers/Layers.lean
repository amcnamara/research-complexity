/- The unary maps and their common words. Index both shores by I. -/
import Init
set_option autoImplicit false
namespace Overlap

abbrev Word (E : Type) := Bool × (E → Bool)

structure Links (I E : Type) where
  left : E → I
  right : E → I
  row : I → E
  col : I → E
  off : I → Bool
  row_at : ∀ i, left (row i) = i
  col_at : ∀ j, right (col j) = j
  skip : ∀ j, off (left (col j)) = false
  active : ∃ i, off i = true

variable {I E : Type} (g : Links I E)

def origin : Word E := (false, fun _ => false)

def tailWord (u : I → Bool) : Word E :=
  (false, fun e => xor (g.off (g.left e)) (u (g.left e)))

def headWord (v : I → Bool) : Word E :=
  (false, fun e => xor (g.off (g.left e)) (v (g.right e)))

def succ (x : Word E) : Word E :=
  (false, fun e => xor (g.off (g.left e)) (x.2 (g.row (g.right e))))

def pred (x : Word E) : Word E :=
  (false, fun e => x.2 (g.col (g.left e)))

theorem ps (x : Word E) :
    pred g (succ g x) = (false, fun e => x.2 (g.row (g.left e))) := by
  simp [pred, succ, g.skip, g.col_at]

theorem sp (x : Word E) :
    succ g (pred g x) = headWord g (fun j => x.2 (g.col j)) := by
  simp [succ, pred, headWord, g.row_at]

theorem tails (x : Word E) :
    pred g (succ g x) = x ↔ ∃ u, x = tailWord g u := by
  rw [ps]
  constructor
  · intro h
    refine ⟨fun i => xor (g.off i) (x.2 (g.row i)), ?_⟩
    simpa [tailWord] using h.symm
  · rintro ⟨u, rfl⟩
    simp [tailWord, g.row_at]

theorem heads (x : Word E) :
    succ g (pred g x) = x ↔ ∃ v, x = headWord g v := by
  rw [sp]
  constructor
  · exact fun h => ⟨_, h.symm⟩
  · rintro ⟨v, rfl⟩
    simp [headWord, g.col_at, g.skip]

theorem source :
    pred g origin = origin ∧ succ g origin ≠ origin ∧
    pred g (succ g origin) = origin ∧
    succ g origin = tailWord g (fun _ => false) ∧
    succ g origin = headWord g (fun _ => false) := by
  refine ⟨rfl, ?_, ?_, rfl, rfl⟩
  · obtain ⟨i, hi⟩ := g.active
    intro h
    have bad := congrArg (fun x : Word E => x.2 (g.row i)) h
    simp [succ, origin, g.row_at, hi] at bad
  · rw [ps]
    rfl

/-- This is the connectedness consequence used for the two constant words. -/
def propagates : Prop :=
  ∀ u v : I → Bool, (∀ e, u (g.left e) = v (g.right e)) →
    ∃ c, ∀ i, u i = c

theorem common (h : propagates g) (x : Word E) :
    (pred g (succ g x) = x ∧ succ g (pred g x) = x) ↔
    ∃ c, x = tailWord g (fun _ => c) := by
  rw [tails, heads]
  constructor
  · rintro ⟨⟨u, rfl⟩, v, eq⟩
    have agree (e : E) : u (g.left e) = v (g.right e) := by
      have entry := congrArg (fun w : Word E => xor (g.off (g.left e)) (w.2 e)) eq
      simpa [tailWord, headWord] using entry
    obtain ⟨c, hc⟩ := h u v agree
    exact ⟨c, congrArg (tailWord g) (funext hc)⟩
  · rintro ⟨c, rfl⟩
    exact ⟨⟨_, rfl⟩, ⟨fun _ => c, rfl⟩⟩

theorem distinct :
    tailWord g (fun _ => false) ≠ tailWord g (fun _ => true) := by
  obtain ⟨i, hi⟩ := g.active
  intro h
  have bad := congrArg (fun x : Word E => x.2 (g.row i)) h
  simp [tailWord, g.row_at, hi] at bad

#print axioms ps
#print axioms sp
#print axioms tails
#print axioms heads
#print axioms source
#print axioms common
#print axioms distinct
end Overlap
