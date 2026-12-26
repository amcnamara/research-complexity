import Std

/- One fixed input and token coloring in slack.md. L lists the high tokens.
   The auxiliary row test takes the mask and its negative token wires.
   Soundness of the auxiliary test with exact signs is a hypothesis. -/
namespace NativeLinks

variable {I Color : Type} [DecidableEq I] [DecidableEq Color]
variable (L : List I) (f : I → Color) (l d : Nat)
variable (aux : List Color → (I → Prop) → Prop)

def remaining (C : List Color) := L.filter (fun i => decide (f i ∉ C))

def positiveAux : Prop :=
  ∀ (C : List Color) (x y : I → Prop),
    (∀ i, f i ∉ C → x i → y i) → aux C x → aux C y

-- Only positive uses of the remaining tokens, thresholds and child outputs.
def gate : Nat → List Color → Prop
  | 0, C => aux C (fun i => l ≤ ((remaining L f C).erase i).length)
  | n+1, C => aux C (fun i =>
      (∃ j ∈ L, j ≠ i ∧ f j = f i) ∨ gate n (f i :: C))

theorem yesGate (inc : positiveAux f aux) (many : l ≤ L.length)
    (exact : ∀ C : List Color, C.length ≤ d → (∀ j ∈ L, f j ∉ C) →
      aux C (fun i => i ∉ L))
    (n : Nat) (C : List Color) (size : C.length + n = d)
    (empty : ∀ j ∈ L, f j ∉ C) :
    gate L f l aux n C := by
  induction n generalizing C with
  | zero =>
    rw [gate]
    refine inc _ _ _ ?_ (exact C (by omega) empty)
    intro i _ hi
    have rem : remaining L f C = L :=
      List.filter_eq_self.mpr (fun j hj => decide_eq_true (empty j hj))
    rwa [rem, List.erase_of_not_mem hi]
  | succ n ih =>
    rw [gate]
    refine inc _ _ _ ?_ (exact C (by omega) empty)
    intro i _ hi
    by_cases h : ∃ j ∈ L, j ≠ i ∧ f j = f i
    · exact Or.inl h
    right
    apply ih (f i :: C) (by simp; omega)
    intro j hj mem
    rcases List.mem_cons.mp mem with he | he
    · exact h ⟨j, hj, fun e => hi (e ▸ hj), he⟩
    · exact empty j hj he

omit [DecidableEq I] in
theorem drop (C : List Color) (i : I) (hi : i ∈ L) (fresh : f i ∉ C) :
    (remaining L f (f i :: C)).length < (remaining L f C).length := by
  have he : remaining L f (f i :: C) =
      (remaining L f C).filter (fun j => decide (f j ≠ f i)) := by
    unfold remaining
    rw [List.filter_filter]
    apply List.filter_congr
    intro j _
    simp [Bool.eq_iff_iff, and_comm]
  rw [he]
  exact List.length_filter_lt_length_iff_exists.mpr
    ⟨i, List.mem_filter.mpr ⟨hi, decide_eq_true fresh⟩, by simp⟩

theorem noGate (inc : positiveAux f aux)
    (separate : ∀ i ∈ L, ∀ j ∈ L, f j = f i → j = i)
    (exact : ∀ C : List Color, C.length ≤ d → ¬aux C (fun i => i ∉ L))
    (n : Nat) (C : List Color) (size : C.length + n = d)
    (few : (remaining L f C).length ≤ l + n) :
    ¬gate L f l aux n C := by
  induction n generalizing C with
  | zero =>
    rw [gate]
    intro h
    refine exact C (by omega) (inc _ _ _ ?_ h)
    intro i fresh high hi
    have hm : i ∈ remaining L f C := List.mem_filter.mpr ⟨hi, decide_eq_true fresh⟩
    have pos := List.length_pos_of_mem hm
    rw [List.length_erase_of_mem hm] at high
    omega
  | succ n ih =>
    rw [gate]
    intro h
    refine exact C (by omega) (inc _ _ _ ?_ h)
    intro i fresh high hi
    rcases high with ⟨j, hj, neq, eq⟩ | child
    · exact neq (separate i hi j hj eq)
    · have hlt := drop L f C i hi fresh
      exact ih (f i :: C) (by simp; omega) (by omega) child

-- Shifted cuts through start b, with ordinary cuts beyond b+e.
theorem shift (w b e : Nat) :
    w + (if w ≤ b then e else 0) ≤ min (w + e) (b + e) + (w - (b + e)) := by
  split <;> omega

#print axioms yesGate
#print axioms noGate
#print axioms shift

end NativeLinks
