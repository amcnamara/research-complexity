import Std

namespace BandPacking

/-- If H fires on a subword at a chain prefix, it fires at its own upper
    endpoint too. The active argument is held fixed in this step. -/
theorem support {u v x y : Nat} (uv : u ≤ v) (small : y ≤ x)
    (f : Prop) (H : Nat → Prop) (mono : ∀ i j, i ≤ j → H i → H j)
    (sound : H (v - y) → f) (fires : H (u - x)) : f :=
  sound (mono _ _ (by omega) fires)

variable {S V A : Type}

/-- A deletion in one pattern forces a zero. A deletion at a different
    candidate forces that same edge high. Abstract both consequences of
    containment in a box at the upper word (or of positive rail propagation). -/
theorem menu (serves : S → Prop) (del : S → V × A)
    (P N : V × A → Prop)
    (absent : ∀ s, serves s → N (del s))
    (required : ∀ s, serves s → ∀ e, e.1 ≠ (del s).1 → P e)
    (anchors : List A) (allA : ∀ a, a ∈ anchors)
    (vary : List (V × A)) (lists : ∀ e, P e → N e → e ∈ vary) :
    ∃ choices : List (V × A), choices.length ≤ max anchors.length vary.length ∧
      ∀ s, serves s → del s ∈ choices := by
  classical
  by_cases one : ∃ j, ∀ s, serves s → (del s).1 = j
  · obtain ⟨j, fj⟩ := one
    refine ⟨anchors.map (fun a => (j, a)), by rw [List.length_map]; omega, ?_⟩
    intro s hs
    exact List.mem_map.mpr ⟨(del s).2, allA _, by rw [← fj s hs]⟩
  · refine ⟨vary, by omega, ?_⟩
    intro s hs
    refine lists _ ?_ (absent s hs)
    apply Classical.byContradiction
    intro missing
    apply one
    refine ⟨(del s).1, fun t ht => ?_⟩
    apply Classical.byContradiction
    intro diff
    exact missing (required t ht (del s) (Ne.symm diff))

private theorem count {T : Type} (xs ys : List T) (unique : xs.Nodup)
    (sub : ∀ t, t ∈ xs → t ∈ ys) : xs.length ≤ ys.length := by
  classical
  induction xs generalizing ys with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨notMem, ht⟩ := List.nodup_cons.mp unique
    have mem := sub x (by simp)
    have h : xs.length ≤ (ys.erase x).length := by
      apply ih _ ht
      intro t hm
      have diff : t ≠ x := by intro e; exact notMem (e ▸ hm)
      exact (List.mem_erase_of_ne diff).mpr (sub t (List.mem_cons_of_mem _ hm))
    rw [List.length_erase_of_mem mem] at h
    cases ys with
    | nil => simp at mem
    | cons => simp only [List.length_cons] at h ⊢; omega

def rectangle {E : Type} : List (List E) → List (List E)
  | [] => [[]]
  | g :: gs => g.flatMap fun e => (rectangle gs).map (e :: ·)

def volume {E : Type} : List (List E) → Nat
  | [] => 1
  | g :: gs => g.length * volume gs

theorem capacity {E : Type} (groups : List (List E)) :
    (rectangle groups).length = volume groups := by
  induction groups with
  | nil => rfl
  | cons g gs ih =>
    rw [rectangle, volume]
    induction g with
    | nil => simp
    | cons a g step =>
      rw [List.flatMap_cons, List.length_append, List.length_map, ih, step,
          List.length_cons, Nat.succ_mul, Nat.add_comm]

/-- A pattern may use a different rectangle from every other pattern. -/
theorem cover {E : Type} (patterns : List (List E)) (boxes : List (List (List E)))
    (unique : patterns.Nodup)
    (covers : ∀ w, w ∈ patterns → ∃ box, box ∈ boxes ∧ w ∈ rectangle box) :
    patterns.length ≤ (boxes.map volume).sum := by
  have h := count patterns (boxes.flatMap rectangle) unique
    (fun w hw => List.mem_flatMap.mpr (covers w hw))
  simpa only [List.length_flatMap, capacity] using h

#print axioms support
#print axioms menu
#print axioms capacity
#print axioms cover

end BandPacking
