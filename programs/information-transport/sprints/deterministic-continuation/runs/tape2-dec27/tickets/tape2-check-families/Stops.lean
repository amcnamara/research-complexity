import Std

/-!
Two interfaces for the review. Visits have at most one grid crossing,
on the last move. The optional signal is the designated leftward event,
tagged by its edge. All other moves, including unlabelled exits, count.
-/

namespace ReaderFamilies

abbrev Signal := Int × Bool

structure Visit where
  tile : Nat
  moves : Nat
  signal : Option Signal
  charged : moves = 0 → signal = none

def cost (xs : List Visit) := (xs.map Visit.moves).sum

def onTile (i : Nat) (xs : List Visit) :=
  xs.filter fun v => v.tile == i

def ports (i : Nat) (xs : List Visit) :=
  (onTile i xs).map Visit.signal

/-- Within a partially observed visit there is no exit yet. -/
def through : Nat → List Visit → List Signal
  | _, [] => []
  | p, v :: vs =>
    if v.moves ≤ p then v.signal.toList ++ through (p - v.moves) vs
    else []

private theorem noBudget (xs : List Visit) : through 0 xs = [] := by
  induction xs with
  | nil => rfl
  | cons v vs ih =>
    by_cases h : v.moves = 0
    · simp [through, h, v.charged h, ih]
    · simp [through, h]

theorem exactStop (xs tail : List Visit) :
    through (cost xs) (xs ++ tail) = xs.filterMap Visit.signal := by
  induction xs with
  | nil => exact noBudget tail
  | cons v vs ih =>
    have h : cost (v :: vs) = v.moves + cost vs := by simp [cost]
    rw [h, List.cons_append, through, if_pos (Nat.le_add_right _ _),
        Nat.add_sub_cancel_left, ih, List.filterMap_cons]
    cases v.signal <;> rfl

/-- Local lists and the order of the tiles determine the global signal order. -/
theorem weave (xs ys : List Visit)
    (order : xs.map Visit.tile = ys.map Visit.tile)
    (same : ∀ i, ports i xs = ports i ys) :
    xs.filterMap Visit.signal = ys.filterMap Visit.signal := by
  induction xs generalizing ys with
  | nil =>
    cases ys with
    | nil => rfl
    | cons => simp at order
  | cons v vs ih =>
    cases ys with
    | nil => simp at order
    | cons w ws =>
      obtain ⟨tile, rest⟩ := List.cons.inj order
      have first := same v.tile
      simp [ports, onTile, ← tile] at first
      have tail : ∀ i, ports i vs = ports i ws := by
        intro i
        by_cases eq : v.tile = i
        · subst i; exact first.2
        · simpa [ports, onTile, ← tile, eq] using same i
      rw [List.filterMap_cons, List.filterMap_cons, first.1, ih ws rest tail]

private def below (n : Nat) (xs : List Visit) :=
  cost (xs.filter fun v => decide (v.tile < n))

private theorem nextTile (n : Nat) (xs : List Visit) :
    below (n + 1) xs = below n xs + cost (onTile n xs) := by
  induction xs with
  | nil => simp [below, onTile, cost]
  | cons v vs ih =>
    unfold below onTile cost at *
    rcases Nat.lt_trichotomy v.tile n with lt | eq | gt
    · have lt' : v.tile < n + 1 := by omega
      have ne : v.tile ≠ n := by omega
      simp [lt, lt', ne, ih, Nat.add_assoc]
    · simp [eq, ih, Nat.add_left_comm]
    · have lt : ¬v.tile < n := by omega
      have lt' : ¬v.tile < n + 1 := by omega
      have ne : v.tile ≠ n := by omega
      simp [lt, lt', ne, ih]

private theorem finiteCover (xs : List Visit) (t : Nat)
    (bound : ∀ v ∈ xs, v.tile < t) : below t xs = cost xs := by
  unfold below
  congr 1
  apply List.filter_eq_self.mpr
  intro v hv
  simpa using bound v hv

theorem sameCost (xs ys : List Visit)
    (bill : ∀ i, cost (onTile i xs) = cost (onTile i ys)) :
    cost xs = cost ys := by
  have partials (n : Nat) : below n xs = below n ys := by
    induction n with
    | zero =>
      have empty (zs : List Visit) : below 0 zs = 0 := by
        induction zs with
        | nil => rfl
        | cons v vs ih => simpa [below] using ih
      rw [empty, empty]
    | succ n ih => rw [nextTile, nextTile, ih, bill n]
  have cover (vs : List Visit) : ∃ n, ∀ v ∈ vs, v.tile < n := by
    induction vs with
    | nil => exact ⟨0, by simp⟩
    | cons v vs ih =>
      obtain ⟨n, hn⟩ := ih
      refine ⟨n + v.tile + 1, ?_⟩
      intro w hw
      rcases List.mem_cons.mp hw with rfl | hm
      · omega
      · have := hn w hm
        omega
  obtain ⟨n, hn⟩ := cover xs
  obtain ⟨m, hm⟩ := cover ys
  have eq := partials (n + m)
  rw [finiteCover xs _ (fun v hv => by have := hn v hv; omega),
      finiteCover ys _ (fun v hv => by have := hm v hv; omega)] at eq
  exact eq

/-- Only per-tile bills are matched. Later moves are arbitrary. -/
theorem replay (xs ys rest₁ rest₂ : List Visit) (P : Nat)
    (stop : cost xs = P)
    (order : xs.map Visit.tile = ys.map Visit.tile)
    (same : ∀ i, ports i xs = ports i ys)
    (bill : ∀ i, cost (onTile i xs) = cost (onTile i ys)) :
    cost ys = P ∧ through P (xs ++ rest₁) = through P (ys ++ rest₂) := by
  have pay := (sameCost xs ys bill).symm.trans stop
  refine ⟨pay, ?_⟩
  have left := exactStop xs rest₁
  have right := exactStop ys rest₂
  rw [stop] at left
  rw [pay] at right
  exact left.trans ((weave xs ys order same).trans right.symm)

/-- A strip with internal edges numbered from zero. Width is in edges. -/
def passes (length width : Nat) (x y : Nat → List Bool) : Prop :=
  ∀ t, t + width ≤ length → ∃ e, t ≤ e ∧ e < t + width ∧ x e = y e

/-- Each application can use a different agreeing edge. Only the length
    of the older fields is needed to separate them from the block data. -/
theorem decodeBlock {length width start span : Nat} {x y : Nat → List Bool}
    (agree : passes length width x y)
    (fits : start + span ≤ length) (long : width ≤ span)
    {old₁ old₂ block₁ block₂ : List Bool}
    (fields : old₁.length = old₂.length)
    (onBlock : ∀ e, start ≤ e → e < start + span →
      x e = old₁ ++ block₁ ∧ y e = old₂ ++ block₂) :
    old₁ = old₂ ∧ block₁ = block₂ := by
  obtain ⟨e, lo, hi, eq⟩ := agree start (by omega)
  obtain ⟨left, right⟩ := onBlock e lo (by omega)
  rw [left, right] at eq
  exact ⟨List.append_inj_left eq fields, List.append_inj_right eq fields⟩

#print axioms exactStop
#print axioms weave
#print axioms sameCost
#print axioms replay
#print axioms decodeBlock

end ReaderFamilies
