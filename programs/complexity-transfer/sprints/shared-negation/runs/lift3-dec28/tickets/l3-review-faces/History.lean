import Forcing

/-! A reached history is needed only on the current face. Track the
actual leaf budget separately for every point still attainable. -/
namespace FaceReview

variable {α : Type} [DecidableEq α]
abbrev Point (α : Type) := α → Bool

def IsFace (f : Point α → Point α) (support : List α) :=
  ∀ i, (i ∈ support → ∀ x y, f x i = f y i) ∧
       (i ∉ support → ∀ x, f x i = x i)

def write (s : List α) (b : Bool) (x : Point α) : Point α :=
  fun i => if i ∈ s then b else x i

theorem grow {f : Point α → Point α} {p : List α} (old : IsFace f p)
    (s : List α) (b : Bool) :
    IsFace (fun x => f (write s b x)) (p ++ s) := by
  intro i
  constructor
  · intro hi x y
    by_cases hp : i ∈ p
    · exact (old i).1 hp _ _
    · have hs := (List.mem_append.mp hi).resolve_left hp
      dsimp only
      rw [(old i).2 hp, (old i).2 hp]
      simp [write, hs]
  · intro hi x
    have hp : i ∉ p := fun h => hi (List.mem_append.mpr (.inl h))
    have hs : i ∉ s := fun h => hi (List.mem_append.mpr (.inr h))
    dsimp only
    rw [(old i).2 hp]
    simp [write, hs]

variable (bit : Point α → Nat → Bool) (leaves : Point α → Nat → Nat)

def Stable (f : Point α → Point α) (j : Nat) :=
  ∀ i < j, ∀ x y, bit (f x) i = bit (f y) i

def paid (x : Point α) : Nat → Nat
  | 0 => 0
  | i+1 => paid x i + (leaves x i).sqrt

/-- Once a face has a common history, substitute its fixed switches into
that history's formula. No description away from this face is required. -/
theorem pathBudget (j cap : Nat)
    (describe : ∀ i < j, ∀ f p, IsFace f p → Stable bit f i →
      ∃ n, FormulaReview.Formula α (fun x => bit (f x) i) n ∧
        ∀ x, n ≤ leaves (f x) i)
    (limit : ∀ x, paid leaves x j ≤ cap) :
    ∃ f p, IsFace f p ∧ Stable bit f j ∧ p.length ≤ cap := by
  have step (t : Nat) (ht : t ≤ j) :
      ∃ f p, IsFace f p ∧ Stable bit f t ∧
        ∀ x, p.length ≤ paid leaves (f x) t := by
    induction t with
    | zero =>
      refine ⟨id, [], ?_, ?_, fun _ => Nat.zero_le _⟩
      · intro i
        simp
      · intro i hi
        omega
    | succ t ih =>
      obtain ⟨f, p, old, stable, spent⟩ := ih (by omega)
      obtain ⟨n, form, size⟩ := describe t ht f p old stable
      obtain ⟨b, s, pinned, short⟩ := FormulaReview.force form
      have fixed (x : Point α) : bit (f (write s b x)) t = b :=
        pinned (write s b x) (fun i hi => by simp [write, hi])
      refine ⟨_, _, grow old s b, ?_, ?_⟩
      · intro i hi x y
        by_cases h : i < t
        · exact stable i h _ _
        · have eq : i = t := by omega
          rw [eq, fixed, fixed]
      · intro x
        rw [List.length_append, paid]
        exact Nat.add_le_add (spent _) (Nat.le_trans short (Nat.sqrt_le_sqrt (size _)))
  obtain ⟨f, p, hf, hs, bound⟩ := step j (Nat.le_refl j)
  exact ⟨f, p, hf, hs, Nat.le_trans (bound (fun _ => false)) (limit _)⟩

#print axioms grow
#print axioms pathBudget
end FaceReview
