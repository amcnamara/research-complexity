import Std

namespace NativeCore

/- Each entry gives the number of selected external edges at a port.
   The path starts and ends at a port. i is the contribution from
   a link immediately before the first port of this suffix. -/
inductive Covered : Nat → List Nat → Prop where
  | last (i z : Nat) (port : i + z = 1) : Covered i [z]
  | more (i z l r : Nat) (tail : List Nat)
      (port : i + z + l = 1) (link : l + r = 1)
      (rest : Covered r tail) : Covered i (z :: tail)

theorem portCount {i : Nat} {xs : List Nat} (ok : Covered i xs) :
    i + xs.sum = 1 := by
  induction ok with
  | last i z port => simpa using port
  | more i z l r tail port link rest ih =>
    rw [List.sum_cons]
    omega

theorem realize (i : Nat) (xs : List Nat) (ne : xs ≠ []) (size : i + xs.sum = 1) :
    Covered i xs := by
  induction xs generalizing i with
  | nil => contradiction
  | cons z tail ih =>
    rw [List.sum_cons] at size
    by_cases h : tail = []
    · subst tail
      simp only [List.sum_nil, Nat.add_zero] at size
      exact .last i z size
    · exact .more i z tail.sum (i+z) tail (by omega) (by omega)
        (ih (i+z) h (by omega))

theorem trailingZero (xs : List Nat) : (xs ++ [0]).sum = xs.sum := by
  induction xs with
  | nil => simp
  | cons z tail ih => simp [ih]

-- Endpoints have only external edges into saturated cycles.
theorem path (xs : List Nat) :
    Covered 0 (0 :: (xs ++ [0])) ↔ xs.sum = 1 := by
  constructor
  · intro h
    simpa [trailingZero] using portCount h
  · intro h
    apply realize _ _ (by simp)
    simpa [trailingZero] using h

-- The same selected external edges occur in the two endpoint lists.
theorem allPaths {V E : Type} (incident : V → List E) (allowed : E → Prop) :
    (∃ select : E → Nat, (∀ e, select e = 1 → allowed e) ∧
       ∀ v, Covered 0 (0 :: (((incident v).map select) ++ [0]))) ↔
    (∃ select : E → Nat, (∀ e, select e = 1 → allowed e) ∧
       ∀ v, ((incident v).map select).sum = 1) := by
  simp only [path]

-- The host counts include both data and constant positions.
theorem counts (m h : Nat) (hm : h ≤ m) :
    (116*m + (4*m+4*h) + (2*m+6*h) + 10*m = 132*m+10*h) ∧
    (132*m+10*h + m + 15*m + (3*m-3*h) + 29*m + 2*h = 3*(60*m+3*h)) ∧
    (3*(60*m+3*h) ≤ 189*m) := by omega

-- The smaller side is bounded using whichever side has fewer representatives.
theorem cut (vertices labels split cross boundary : Nat)
    (volume : vertices ≤ 132*(labels+split))
    (expansion : labels ≤ cross+16*split)
    (internal : cross+split ≤ boundary) :
    vertices ≤ 2244*boundary := by omega

-- An adverse optional assignment in one group. Data may be chosen afterwards.
theorem adverse (o f b u : Nat) (more : f < o) :
    ∃ extra : Nat, (extra = 0 ∨ extra = o) ∧
      ∀ data ≤ f, b + extra + data < u ∨ u+1 ≤ b + extra + data := by
  by_cases h : b+f < u
  · exact ⟨0, Or.inl rfl, by intros; omega⟩
  · exact ⟨o, Or.inr rfl, by intros; omega⟩

-- The middle index is the fixed substitution for the whole interval.
def keep (m h a : Nat) := 8*m-3*h-a
def lowerWeight (m h : Nat) := 140*m+7*h
def imageWeight (m h w k : Nat) := 132*m+10*h+w+k


theorem sandwich {m h a t D : Nat} (small : h ≤ m) (start : a ≤ m)
    (offset : t ≤ D) (span : D ≤ m) (f : Nat → Prop)
    (mono : ∀ j k, j ≤ k → f j → f k) (good bad : Prop)
    (yes : good → ∀ j, 3*m ≤ j → j ≤ 9*m →
      imageWeight m h (a+t) j = lowerWeight m h → f j)
    (no : bad → ∀ j, 3*m ≤ j → j ≤ 9*m →
      imageWeight m h (a+t) j = lowerWeight m h + D → ¬f j) :
    (good → f (keep m h a)) ∧ (bad → ¬f (keep m h a)) := by
  unfold imageWeight lowerWeight at yes no
  unfold keep
  constructor
  · intro hg
    apply mono (8*m-3*h-a-t) _ (by omega)
    apply yes hg <;> omega
  · intro hb hm
    apply no hb (8*m-3*h-a+D-t) (by omega) (by omega) (by omega)
    exact mono _ _ (by omega) hm

-- For a fixed original word we AND n copies, using a different fixed
-- number of universal pairs and a different translated start for each.
theorem recover {m h t D n δ : Nat} (small : h ≤ m) (defect : δ ≤ n)
    (offset : t ≤ D) (span : D ≤ m) (a : Nat → Nat) (start : ∀ j < n, a j ≤ m)
    (f : Nat → Nat → Prop)
    (mono : ∀ j < n, ∀ k r, k ≤ r → f j k → f j r)
    (yes : ∀ j < n, δ - j = 0 → ∀ k, 3*m ≤ k → k ≤ 9*m →
      imageWeight m h (a j+t) k = lowerWeight m h → f j k)
    (no : ∀ j < n, δ - j = 1 → ∀ k, 3*m ≤ k → k ≤ 9*m →
      imageWeight m h (a j+t) k = lowerWeight m h + D → ¬f j k) :
    (∀ j < n, f j (keep m h (a j))) ↔ δ = 0 := by
  have res (j : Nat) (hj : j < n) :=
    sandwich small (start j hj) offset span (f j) (mono j hj)
      (δ-j = 0) (δ-j = 1) (yes j hj) (no j hj)
  constructor
  · intro pass
    apply Classical.byContradiction
    intro hδ
    have hj : δ-1 < n := by omega
    exact (res (δ-1) hj).2 (by omega) (pass _ hj)
  · intro ok j hj
    exact (res j hj).1 (by omega)

#print axioms allPaths
#print axioms counts
#print axioms cut
#print axioms adverse
#print axioms sandwich
#print axioms recover

end NativeCore
