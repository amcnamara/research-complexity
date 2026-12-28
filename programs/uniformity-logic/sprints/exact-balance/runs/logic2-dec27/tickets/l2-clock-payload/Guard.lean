import Std

/-! Local checks for the literal data row and a consecutive pair of rows. -/
namespace Payload

structure Cell where
  read : Nat
  write : Nat
  move : Nat
deriving DecidableEq

def bits (a : Cell) := 3 + a.read + a.write + a.move

def possible (a : Cell) (cap : Nat) : Prop :=
  a.read ≤ cap ∧ a.write ≤ cap ∧ a.move ≤ 2 ∧ (a.move = 1 → a.write = 0)

-- Cell two contains the result of the write. The other cells are blank,
-- except for a guard at cell four. The head is at 1 + the move index.
def after (a : Cell) (cap j : Nat) :=
  if j = 4 then cap+1 else if j = 2 then a.write else 0

theorem guard {a : Cell} {cap : Nat} (h : possible a cap) :
    let head := 1 + a.move
    1 ≤ head ∧ head ≤ 3 ∧ after a cap head = 0 ∧
    (∀ j, head ≤ j → j < 4 → after a cap j ≠ cap+1) ∧
    after a cap 4 = cap+1 ∧
    (⟨a.read, after a cap (4-2), 3-(4-head)⟩ : Cell) = a := by
  rcases a with ⟨r, w, m⟩
  simp only [possible] at h
  dsimp [after]
  refine ⟨by omega, by omega, ?_, ?_, rfl, ?_⟩
  · split <;> first | omega | split <;> omega
  · intro j hj hj'
    split <;> first | omega | split <;> omega
  · congr 1
    omega

-- The fixed address has one data row. All simultaneous symbol tests must
-- agree with its read fields. Every such proposal is made only once.
theorem uniqueReads {I : Type} (a : I → Cell) (u : I → Nat) :
    (∀ i, u i = (a i).read) ↔ u = fun i => (a i).read := by
  exact ⟨fun h => funext h, fun h i => congrFun h i⟩

-- A read immediately after staying is forced.
def redact (a : Cell) : Cell :=
  { a with write := if a.move = 1 then 0 else a.write }

def restore (b : Cell) (r : Nat) : Cell :=
  { b with write := if b.move = 1 then r else b.write }

theorem restoreCell (a : Cell) (r : Nat) (h : a.move = 1 → r = a.write) :
    restore (redact a) r = a ∧ bits (redact a) ≤ bits a := by
  rcases a with ⟨u, v, m⟩
  by_cases e : m = 1
  · simp [restore, redact, e, h e, bits]
  · simp [restore, redact, e, bits]

structure Row (I : Type) where
  src : Nat
  dst : Nat
  cells : I → Cell

def follows {I : Type} (a b : Row I) :=
  a.dst = b.src ∧ ∀ i, (a.cells i).move = 1 → (b.cells i).read = (a.cells i).write

def project {I : Type} (a : Row I) :=
  (a.src, fun i => redact (a.cells i))

def fromNext {I : Type} (u v : Nat × (I → Cell)) : Row I :=
  ⟨u.1, v.1, fun i => restore (u.2 i) (v.2 i).read⟩

theorem restoreRow {I : Type} (a b : Row I) (h : follows a b) :
    fromNext (project a) (project b) = a := by
  rcases a with ⟨s, t, f⟩
  change t = b.src ∧ _ at h
  have eq : (fun i => restore (redact (f i)) ((b.cells i).read)) = f :=
    funext fun i => (restoreCell _ _ (h.2 i)).1
  change Row.mk s b.src (fun i => restore (redact (f i)) ((b.cells i).read)) = _
  rw [eq, ← h.1]

#print axioms guard
#print axioms uniqueReads
#print axioms restoreCell
#print axioms restoreRow

end Payload
