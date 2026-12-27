import Std

/-!
The scan argument works along a measured sweep (tests are tags,
observations are visited cells) or along repeated visits to a fixed
cell (tests are cells, observations are successive control tags).
Between the listed observations there may be other steps and stalls.
-/

namespace LocalWindow

variable {Word Frame Test Tag Bit : Type}

/-- Each row reads separating information about the assembled frame.
A donor change between observations needs some allowed reference
matching the test. Only these consequences of legal replay are used. -/
structure Rows (supply refs : Word → Prop) (frame : Word → Frame)
    (z : Word) (test : Test → Frame → Tag) (observe : Nat → Frame → Bit) where
  last : Nat
  owner : Test → Nat → Word
  supplied : ∀ i j, j ≤ last → supply (owner i j)
  allowed : ∀ x, refs x → supply x
  reads : ∀ i j, j ≤ last →
    observe j (frame (owner i j)) = observe j (frame z)
  cover : ∀ f, (∀ j, j ≤ last → observe j f = observe j (frame z)) → f = frame z
  change : ∀ i j, j < last → owner i j ≠ owner i (j+1) →
    ∃ x, refs x ∧ test i (frame x) = test i (frame z)
  separate : (∀ x, refs x → frame x ≠ frame z) →
    ∃ i, ∀ x, refs x → test i (frame x) ≠ test i (frame z)

theorem witness {supply refs : Word → Prop} {frame : Word → Frame}
    {z : Word} {test : Test → Frame → Tag} {observe : Nat → Frame → Bit}
    (r : Rows supply refs frame z test observe) :
    ∃ x, supply x ∧ frame x = frame z := by
  by_cases h : ∃ x, refs x ∧ frame x = frame z
  · obtain ⟨x, hx, e⟩ := h
    exact ⟨x, r.allowed x hx, e⟩
  obtain ⟨i, hi⟩ := r.separate (fun x hx e => h ⟨x, hx, e⟩)
  have stable : ∀ j, j ≤ r.last → r.owner i 0 = r.owner i j := by
    intro j
    induction j with
    | zero => exact fun _ => rfl
    | succ j ih =>
      intro hj
      apply (ih (by omega)).trans
      apply Classical.byContradiction
      intro ne
      obtain ⟨x, hx, eq⟩ := r.change i j (by omega) ne
      exact hi x hx eq
  refine ⟨_, r.supplied i 0 (Nat.zero_le _), r.cover _ ?_⟩
  intro j hj
  rw [stable j hj]
  exact r.reads i j hj

/-- Coordinate tests suffice against one reference when they separate frames. -/
theorem single (frame : Word → Frame) (a z : Word) (test : Test → Frame → Tag)
    (ext : ∀ x y, (∀ i, test i x = test i y) → x = y)
    (diff : ∀ x, x = a → frame x ≠ frame z) :
    ∃ i, ∀ x, x = a → test i (frame x) ≠ test i (frame z) := by
  apply Classical.byContradiction
  intro h
  apply diff a rfl
  apply ext
  intro i
  apply Classical.byContradiction
  intro ne
  apply h
  exact ⟨i, by intro x hx; rw [hx]; exact ne⟩

/-- One frame witness per batch suffices. Code injectivity is required
only between two supplied words at the same cut. -/
theorem live_chain {Pre Code Block : Type}
    (supply : Word → Prop) (z : Word) (n : Nat)
    (pref : Nat → Word → Pre) (code : Nat → Pre → Code) (block : Nat → Word → Block)
    (start : ∃ x, supply x ∧ pref 0 x = pref 0 z)
    (inj : ∀ k, k < n → ∀ x y, supply x → supply y →
      code k (pref k x) = code k (pref k y) → pref k x = pref k y)
    (extendEq : ∀ k, k < n → ∀ x, pref k x = pref k z →
      block k x = block k z → pref (k+1) x = pref (k+1) z)
    (full : ∀ x, pref n x = pref n z → x = z)
    (step : ∀ k, k < n → ∃ x, supply x ∧
      (code k (pref k x), block k x) = (code k (pref k z), block k z)) :
    supply z := by
  have live : ∀ j, j ≤ n → ∃ x, supply x ∧ pref j x = pref j z := by
    intro j
    induction j with
    | zero => exact fun _ => start
    | succ j ih =>
      intro hj
      obtain ⟨y, sy, ey⟩ := ih (by omega)
      obtain ⟨x, sx, eq⟩ := step j (by omega)
      obtain ⟨ec, eb⟩ := Prod.mk.inj eq
      have ex := inj j (by omega) x y sx sy (by rw [ey]; exact ec)
      exact ⟨x, sx, extendEq j (by omega) x (ex.trans ey) eb⟩
  obtain ⟨x, sx, ex⟩ := live n (Nat.le_refl _)
  exact full x ex ▸ sx

/-- If a record cannot support a splice outside *any* pair,
its entire fibre is constant on one side of the cut. -/
theorem fibre {Left Right : Type} (seen : Word → Prop)
    (l : Word → Left) (r : Word → Right)
    (pairs : ∀ x y, seen x → seen y → l x = l y ∨ r x = r y) :
    (∀ x y, seen x → seen y → l x = l y) ∨
    (∀ x y, seen x → seen y → r x = r y) := by
  by_cases h : ∃ x y, seen x ∧ seen y ∧ l x ≠ l y
  · obtain ⟨x, y, sx, sy, ne⟩ := h
    have e := (pairs x y sx sy).resolve_left ne
    have fixed : ∀ a, seen a → r x = r a := by
      intro a sa
      rcases pairs x a sx sa with left | right
      · exact e.trans ((pairs y a sy sa).resolve_left
          (fun same => ne (left.trans same.symm)))
      · exact right
    exact Or.inr (fun a b sa sb => (fixed a sa).symm.trans (fixed b sb))
  · exact Or.inl (fun x y sx sy => Classical.byContradiction
      (fun ne => h ⟨x, y, sx, sy, ne⟩))

#print axioms witness
#print axioms single
#print axioms live_chain
#print axioms fibre

end LocalWindow
