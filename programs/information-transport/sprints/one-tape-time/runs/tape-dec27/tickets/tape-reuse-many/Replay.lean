import Std

/- A local splice theorem. A donor only supplies the chosen visits.
   Its other times, input positions and work cells need no common trace. -/
namespace WindowReplay

variable {Tile Block Sym : Type}

abbrev Word (Sym : Type) := Nat → Sym

/-- Public entry and exit requirements (including control and head) can
    be built into run t. A visit is allowed to consume an empty interval. -/
structure Frame (Tile Block Sym : Type) where
  count : Nat
  tile : Nat → Tile
  cursor : Nat → Nat
  forward : ∀ t, t < count → cursor t ≤ cursor (t+1)
  run : Nat → Word Sym → Block → Block → Prop
  localRun : ∀ t, t < count → ∀ x y b c, run t x b c →
    (∀ i, cursor t ≤ i → i ≤ cursor (t+1) → x i = y i) → run t y b c

variable (F : Frame Tile Block Sym)

/-- A chain of paused visits still sees the reference symbol, by looking
    ahead to a consuming visit or the permanent marker. -/
theorem exposed (ref mixed : Word Sym) (donor : Nat → Word Sym)
    (atEnd : mixed (F.cursor F.count) = ref (F.cursor F.count))
    (entry : ∀ t, t < F.count → donor t (F.cursor t) = ref (F.cursor t))
    (owner : ∀ t, t < F.count → ∀ i, F.cursor t ≤ i → i < F.cursor (t+1) →
       mixed i = donor t i) :
    ∀ t, t ≤ F.count → mixed (F.cursor t) = ref (F.cursor t) := by
  have aux : ∀ n t : Nat, t + n = F.count → mixed (F.cursor t) = ref (F.cursor t) := by
    intro n
    induction n with
    | zero =>
      intro t ht
      have eq : t = F.count := by omega
      rw [eq]
      exact atEnd
    | succ n ih =>
      intro t ht
      have lt : t < F.count := by omega
      rcases Nat.lt_or_eq_of_le (F.forward t lt) with pos | same
      · rw [owner t lt _ (Nat.le_refl _) pos]
        exact entry t lt
      · rw [same]
        exact ih (t + 1) (by omega)
  intro t ht
  exact aux (F.count - t) t (by omega)

variable [DecidableEq Tile]

def tape (init : Tile → Block) (out : Nat → Block) : Nat → Tile → Block
  | 0, i => init i
  | t+1, i => if F.tile t = i then out t else tape init out t i

/-- First windows start common. At consecutive visits to a tile, equality
    comes from the same donor or the snapshot at a change of window. -/
theorem ready (init : Tile → Block) (pre out : Nat → Block)
    (first : ∀ j, j < F.count → (∀ k, k < j → F.tile k ≠ F.tile j) →
      init (F.tile j) = pre j)
    (link : ∀ i j, i < j → j < F.count → F.tile i = F.tile j →
      (∀ k, i < k → k < j → F.tile k ≠ F.tile j) → out i = pre j)
    (j : Nat) (hj : j < F.count) : tape F init out j (F.tile j) = pre j := by
  have aux : ∀ t, t ≤ j → (∀ k, t ≤ k → k < j → F.tile k ≠ F.tile j) →
      tape F init out t (F.tile j) = pre j := by
    intro t
    induction t with
    | zero =>
      intro _ gap
      exact first j hj (fun k hk => gap k (Nat.zero_le _) hk)
    | succ i ih =>
      intro bound gap
      rw [tape]
      by_cases h : F.tile i = F.tile j
      · rw [if_pos h]
        exact link i j bound hj h gap
      · rw [if_neg h]
        apply ih (by omega)
        intro k lo hi
        rcases Nat.eq_or_lt_of_le lo with eq | lt
        · rw [← eq]
          exact h
        · exact gap k lt hi
  exact aux j (Nat.le_refl _) (by intro k lo hi; omega)

/-- A supplied local visit can be a different duration from the reference.
    The conclusion is a common tape evolution on the mixed input. -/
theorem splice (ref mixed : Word Sym) (donor : Nat → Word Sym)
    (init : Tile → Block) (pre out : Nat → Block)
    (atEnd : mixed (F.cursor F.count) = ref (F.cursor F.count))
    (entry : ∀ t, t < F.count → donor t (F.cursor t) = ref (F.cursor t))
    (exitSym : ∀ t, t < F.count → donor t (F.cursor (t+1)) = ref (F.cursor (t+1)))
    (owner : ∀ t, t < F.count → ∀ i, F.cursor t ≤ i → i < F.cursor (t+1) →
       mixed i = donor t i)
    (first : ∀ j, j < F.count → (∀ k, k < j → F.tile k ≠ F.tile j) →
      init (F.tile j) = pre j)
    (link : ∀ i j, i < j → j < F.count → F.tile i = F.tile j →
      (∀ k, i < k → k < j → F.tile k ≠ F.tile j) → out i = pre j)
    (visits : ∀ t, t < F.count → F.run t (donor t) (pre t) (out t)) :
    ∃ s : Nat → Tile → Block, s 0 = init ∧
      ∀ t, t < F.count →
        F.run t mixed (s t (F.tile t)) (s (t+1) (F.tile t)) ∧
        ∀ i, F.tile t ≠ i → s (t+1) i = s t i := by
  refine ⟨tape F init out, rfl, ?_⟩
  intro t ht
  constructor
  · rw [ready F init pre out first link t ht, tape, if_pos rfl]
    apply F.localRun t ht _ _ _ _ (visits t ht)
    intro i lo hi
    rcases Nat.lt_or_eq_of_le hi with lt | eq
    · exact (owner t ht i lo lt).symm
    · rw [eq, exitSym t ht]
      exact (exposed F ref mixed donor atEnd entry owner (t+1) ht).symm
  · intro i ne
    rw [tape, if_neg ne]

#print axioms exposed
#print axioms ready
#print axioms splice
end WindowReplay
