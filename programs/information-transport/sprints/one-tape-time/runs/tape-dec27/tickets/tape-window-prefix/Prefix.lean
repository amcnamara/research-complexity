import Std

/-!
A frame is read without change along every measured pass. The pass
over cells 0,...,last starts after an excursion of length s+1 each
way and a one-step turn. The base time includes the fixed approach.
We allow switches wherever just the timed work position matches a
reference. No conditions on vertical handoffs are used here.
-/

namespace PrefixWindow

def visit (base s j : Nat) := base + 2 * (s+1) + 1 + j

theorem recover {base a b j : Nat} (h : visit base a j = visit base b j) :
    a = b := by
  unfold visit at h
  omega

variable {F Y : Type}

/-- Low bit first, with the length fixed by the row. -/
def pack (cell : F → Nat → Bool) (x : F) : List Nat → Nat
  | [] => 0
  | j :: js => (if cell x j then 1 else 0) + 2 * pack cell x js

theorem pack_eq (cell : F → Nat → Bool) (x y : F) (js : List Nat) :
    pack cell x js = pack cell y js ↔ ∀ j ∈ js, cell x j = cell y j := by
  induction js with
  | nil => simp [pack]
  | cons j js ih =>
    rw [pack, pack, List.forall_mem_cons, ← ih]
    cases cell x j <;> cases cell y j <;> simp <;> omega

structure Layout (F : Type) where
  last : Nat
  count : Nat
  cell : F → Nat → Bool
  chunk : Nat → List Nat
  separate : ∀ x y, (∀ j ≤ last, cell x j = cell y j) → x = y
  bound : ∀ i < count, ∀ j ∈ chunk i, j ≤ last
  cover : ∀ j ≤ last, ∃ i < count, j ∈ chunk i

def Layout.tag (l : Layout F) (x : F) (i : Nat) := pack l.cell x (l.chunk i)

/-- One fixed frame u, and the supplying path at every pass and every cell.
The endpoint conventions specify visits by the pre-step time. -/
structure Assembly (l : Layout F) (frame : Y → F) (r : Y) (u : F) where
  base : Nat → Nat
  shift : Nat → Nat
  donor : Nat → Nat → Y
  reads : ∀ i < l.count, ∀ j ≤ l.last,
    l.cell u j = l.cell (frame (donor i j)) j
  times : ∀ i < l.count, ∀ j ≤ l.last,
    visit (base i) (shift i) j = visit (base i) (l.tag (frame (donor i j)) i) j
  seam : ∀ i < l.count, ∀ j < l.last,
    donor i j ≠ donor i (j+1) →
    visit (base i) (shift i) (j+1) = visit (base i) (l.tag (frame r) i) (j+1)

namespace Assembly

variable {l : Layout F} {frame : Y → F} {r : Y} {u : F} (a : Assembly l frame r u)

theorem shifted {i : Nat} (hi : i < l.count) (diff : a.shift i ≠ l.tag (frame r) i) :
    (∀ j ≤ l.last, a.donor i j = a.donor i 0) ∧ u = frame (a.donor i 0) := by
  have unique : ∀ j ≤ l.last, a.donor i j = a.donor i 0 := by
    intro j
    induction j with
    | zero => exact fun _ => rfl
    | succ j ih =>
      intro hj
      have link : a.donor i j = a.donor i (j+1) :=
        Classical.byContradiction fun h => diff (recover (a.seam i hi j hj h))
      exact link.symm.trans (ih (Nat.le_of_succ_le hj))
  refine ⟨unique, l.separate _ _ ?_⟩
  intro j hj
  rw [a.reads i hi j hj, unique j hj]

/-- Each observed bit agrees with the reference if every pass is on time.
Otherwise a single pass supplies the entire frame. -/
theorem supplied (a : Assembly l frame r u) : ∃ y, u = frame y := by
  by_cases h : ∀ i < l.count, a.shift i = l.tag (frame r) i
  · refine ⟨r, l.separate _ _ ?_⟩
    intro j hj
    obtain ⟨i, hi, hjc⟩ := l.cover j hj
    exact (a.reads i hi j hj).trans
      ((pack_eq l.cell (frame (a.donor i j)) (frame r) (l.chunk i)).mp
        ((recover (a.times i hi j hj)).symm.trans (h i hi)) j hjc)
  · obtain ⟨i, h⟩ := Classical.not_forall.mp h
    obtain ⟨hi, diff⟩ := Classical.not_forall.mp h
    exact ⟨_, (a.shifted hi diff).2⟩

/-- The excursion times themselves are canonical, even if some other
observed frame would have the same value for the requested chunk. -/
theorem canonical (i : Nat) (hi : i < l.count) : a.shift i = l.tag u i := by
  let y := frame (a.donor i 0)
  apply (recover (a.times i hi 0 (Nat.zero_le _))).trans
  apply (pack_eq l.cell y u (l.chunk i)).mpr
  intro j hj
  have h := l.bound i hi j hj
  have ht : l.tag y i = l.tag (frame (a.donor i j)) i :=
    (recover (a.times i hi 0 (Nat.zero_le _))).symm.trans (recover (a.times i hi j h))
  exact ((pack_eq l.cell _ _ _).mp ht j hj).trans (a.reads i hi j h).symm

end Assembly

/-- The roles of the two physical label banks may alternate. The
observation layout of the logical triple can vary with the block. -/
structure Edge (S B : Type) where
  src : S
  input : B
  dst : S

variable {S B : Type}

/-- Replaying all the banks realizes the deterministic sequence of block
updates on the assembled input. No injectivity of a transition is assumed.
The pre-label is shared physically with the previous post-label. -/
theorem compose (n : Nat) (source : S)
    (step : Nat → S → B → S) (x : Nat → B) (state expected : Nat → S)
    (start : state 0 = source) (init : expected 0 = source)
    (run : ∀ k < n, expected (k+1) = step k (expected k) (x k))
    (l : Nat → Layout (Edge S B)) (obs : Nat → Y → Edge S B)
    (legal : ∀ k < n, ∀ y, (obs k y).dst = step k (obs k y).src (obs k y).input)
    (ref : Nat → Y)
    (replay : ∀ k < n, Assembly (l k) (obs k) (ref k) ⟨state k, x k, state (k+1)⟩) :
    ∀ k ≤ n, state k = expected k := by
  intro k
  induction k with
  | zero => exact fun _ => start.trans init.symm
  | succ k ih =>
    intro hk
    obtain ⟨y, e⟩ := (replay k hk).supplied
    have h := legal k hk y
    rw [← e] at h
    change state (k+1) = step k (state k) (x k) at h
    rw [run k hk, ← ih (Nat.le_of_succ_le hk)]
    exact h

#print axioms pack_eq
#print axioms Assembly.shifted
#print axioms Assembly.supplied
#print axioms Assembly.canonical
#print axioms compose

end PrefixWindow
