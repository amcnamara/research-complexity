import Std

/- Weighted negative wires in entropy.md. Fix the original input by its
   list H of high flags. Aux consumes the unmasked negative wires after
   overriding C to zero. Its ordinary-circuit semantics is a premise. -/
namespace NativeReuse
variable {I : Type} [DecidableEq I]

-- The failing reference branch needs this OR even at radius zero.
omit [DecidableEq I] in
theorem radiusZero (f : (I → Prop) → Prop)
    (mono : ∀ x y, (∀ i, x i → y i) → f x → f y)
    (r x : I → Prop) [Decidable (f r)] :
    let g := if f r then (∀ i, r i → x i) else (∃ i, ¬ r i ∧ x i)
    (f x → (∀ i, r i → x i) → g) ∧ (¬ f x → (∀ i, x i → r i) → ¬ g) := by
  classical
  dsimp only
  split
  · exact ⟨fun _ hx => hx, fun hn _ hx => hn (mono r x hx (by assumption))⟩
  · rename_i low
    constructor
    · intro hx _
      apply Classical.byContradiction
      intro h
      apply low
      refine mono x r ?_ hx
      intro i hi
      exact Classical.byContradiction fun hr => h ⟨i, hr, hi⟩
    · rintro _ sub ⟨i, hr, hi⟩
      exact hr (sub i hi)

variable (w : I → Nat) (H : List I) (a d : Nat)
variable (aux : List I → (I → Prop) → Prop)

def mass (xs : List I) := (xs.map w).sum

def left (C : List I) := H.filter (fun i => decide (i ∉ C))

theorem dropOne (i : I) (xs : List I) (mem : i ∈ xs) :
    mass w (xs.erase i) + w i = mass w xs := by
  induction xs with
  | nil => contradiction
  | cons y ys ih =>
    by_cases h : y = i
    · subst y
      simp [mass, Nat.add_comm]
    · have hm := (List.mem_cons.mp mem).resolve_left (Ne.symm h)
      have he : (y :: ys).erase i = y :: ys.erase i := by
        simp [List.erase_cons, h]
      rw [he]
      simp only [mass, List.map_cons, List.sum_cons] at ih ⊢
      exact (Nat.add_assoc _ _ _).trans (congrArg (w y + ·) (ih hm))

theorem leftCons (C : List I) (i : I) (nd : H.Nodup) :
    left H (i :: C) = (left H C).erase i := by
  induction H with
  | nil => simp [left]
  | cons y ys ih =>
    obtain ⟨notmem, ndy⟩ := List.nodup_cons.mp nd
    by_cases e : y = i
    · subst y
      have same : left ys (i :: C) = left ys C := by
        rw [ih ndy, List.erase_of_not_mem]
        exact fun h => notmem (List.mem_filter.mp h).1
      have fresh : i ∉ left ys C := fun h => notmem (List.mem_filter.mp h).1
      have unchanged := List.erase_of_not_mem fresh
      unfold left at same unchanged ⊢
      simp at same
      simp only [decide_not] at unchanged
      by_cases h : i ∈ C <;> simp [h, same, unchanged]
    · have ih' := ih ndy
      unfold left at ih' ⊢
      simp at ih'
      by_cases h : y ∈ C <;> simp [h, e, ih', List.erase_cons]

def increasing : Prop :=
  ∀ (C : List I) (r s : I → Prop), (∀ i, i ∉ C → r i → s i) → aux C r → aux C s

-- The fuel only makes the recursion structural. At zero no unmasked
-- extension is affordable on a reachable state.
def gate : Nat → List I → Prop
  | 0, C => aux C (fun i => a ≤ mass w ((left H C).erase i))
  | n+1, C => aux C (fun i =>
      if mass w C + w i ≤ d then gate n (i :: C)
      else a ≤ mass w ((left H C).erase i))

theorem yesGate (inc : increasing aux) (many : a ≤ mass w H)
    (correct : ∀ C, mass w C ≤ d → (∀ j ∈ H, j ∉ C) → aux C (fun i => i ∉ H))
    (n : Nat) (C : List I) (ok : mass w C ≤ d) (empty : ∀ j ∈ H, j ∉ C) :
    gate w H a d aux n C := by
  have terminal : ∀ i, i ∉ H → a ≤ mass w ((left H C).erase i) := by
    intro i hi
    have hl : left H C = H :=
      List.filter_eq_self.mpr (fun j hj => decide_eq_true (empty j hj))
    rwa [hl, List.erase_of_not_mem hi]
  induction n generalizing C with
  | zero =>
    rw [gate]
    exact inc _ _ _ (fun i _ => terminal i) (correct C ok empty)
  | succ n ih =>
    rw [gate]
    refine inc _ _ _ ?_ (correct C ok empty)
    intro i _ hi
    split
    · rename_i afford
      have within : mass w (i :: C) ≤ d := by
        simpa [mass, Nat.add_comm] using afford
      have low : ∀ j ∈ H, j ∉ i :: C := by
        intro j hj
        simp [empty j hj, show j ≠ i from fun e => hi (e ▸ hj)]
      apply ih _ within low
      intro j hj
      have hl : left H (i :: C) = H :=
        List.filter_eq_self.mpr (fun u hu => decide_eq_true (low u hu))
      rwa [hl, List.erase_of_not_mem hj]
    · exact terminal i hi

theorem noGate (inc : increasing aux) (positive : ∀ i, 1 ≤ w i) (nd : H.Nodup)
    (correct : ∀ C, mass w C ≤ d → (∀ j ∈ C, j ∈ H) → ¬ aux C (fun i => i ∉ H))
    (n : Nat) (C : List I) (ok : mass w C ≤ d) (fuel : d ≤ mass w C + n)
    (high : ∀ j ∈ C, j ∈ H) (few : mass w (left H C) + mass w C ≤ a + d) :
    ¬ gate w H a d aux n C := by
  induction n generalizing C with
  | zero =>
    rw [gate]
    intro h
    refine correct C ok high (inc _ _ _ ?_ h)
    intro i fresh passes hi
    have eq := dropOne w i (left H C) (List.mem_filter.mpr ⟨hi, decide_eq_true fresh⟩)
    have pos := positive i
    omega
  | succ n ih =>
    rw [gate]
    intro h
    refine correct C ok high (inc _ _ _ ?_ h)
    intro i fresh passes hi
    have eq := dropOne w i (left H C) (List.mem_filter.mpr ⟨hi, decide_eq_true fresh⟩)
    split at passes
    · have pos := positive i
      have cost : mass w (i :: C) = w i + mass w C := by simp [mass]
      have next : ∀ j ∈ i :: C, j ∈ H := by
        intro j hj
        rcases List.mem_cons.mp hj with rfl | mem
        · exact hi
        · exact high j mem
      refine ih (i :: C) (by omega) (by omega) next ?_ passes
      rw [leftCons H C i nd]
      omega
    · omega

#print axioms radiusZero
#print axioms yesGate
#print axioms noGate
end NativeReuse
