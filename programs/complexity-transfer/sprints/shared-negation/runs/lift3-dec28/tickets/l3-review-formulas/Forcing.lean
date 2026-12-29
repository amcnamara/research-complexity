import Mathlib.Data.Nat.Sqrt

/-! Coordinate certificates for a positive formula. A leaf may be a
constant or a single coordinate of the current cube. Repetitions count
in the proof budget, even if the same coordinate is fixed only once. -/
namespace FormulaReview

variable {α : Type}

abbrev Signal (α : Type) := (α → Bool) → Bool

/-- The absorbing value is false for AND and true for OR. -/
def joinAt (b : Bool) (f g : Signal α) : Signal α :=
  fun x => if f x = b then b else g x

def Forces (f : Signal α) (b : Bool) (s : List α) :=
  ∀ x : α → Bool, (∀ i ∈ s, x i = b) → f x = b

def Paid (f : Signal α) (n : ℕ) :=
  (∃ b, ∀ x, f x = b) ∨
    ∃ s : Bool → List α, (∀ b, Forces f b (s b)) ∧
      (s false).length * (s true).length ≤ n

private theorem rotate (s : Bool → List α) (b : Bool) :
    (s b).length * (s (!b)).length = (s false).length * (s true).length := by
  cases b
  · rfl
  · exact Nat.mul_comm _ _

private theorem shorter {f g : Signal α} {n m : ℕ} (b : Bool)
    (u v : Bool → List α) (hu : ∀ z, Forces f z (u z)) (hv : ∀ z, Forces g z (v z))
    (a : (u false).length * (u true).length ≤ n)
    (c : (v false).length * (v true).length ≤ m)
    (h : (u b).length ≤ (v b).length) : Paid (joinAt b f g) (n+m) := by
  let s := fun z => if z = b then u b else u (!b) ++ v (!b)
  have hb : s b = u b := if_pos rfl
  have hn : s (!b) = u (!b) ++ v (!b) := if_neg (by cases b <;> decide)
  right
  refine ⟨s, ?_, ?_⟩
  · intro z
    by_cases hz : z = b
    · rw [hz, hb]
      intro x hx
      exact if_pos (hu b x hx)
    · have eq : z = !b := by cases z <;> cases b <;> simp_all
      rw [eq, hn]
      intro x hx
      have hf := hu (!b) x (fun i hi => hx i (List.mem_append.mpr (.inl hi)))
      have hg := hv (!b) x (fun i hi => hx i (List.mem_append.mpr (.inr hi)))
      change (if f x = b then b else g x) = !b
      rw [hf, if_neg (by cases b <;> decide)]
      exact hg
  · rw [← rotate s b, hb, hn, List.length_append, Nat.mul_add]
    rw [← rotate u b] at a
    rw [← rotate v b] at c
    exact Nat.add_le_add a (Nat.le_trans (Nat.mul_le_mul_right _ h) c)

private theorem weaken {f : Signal α} {n m : ℕ} (h : Paid f n) (le : n ≤ m) :
    Paid f m := by
  rcases h with same | ⟨s, hs, cost⟩
  · exact .inl same
  · exact .inr ⟨s, hs, Nat.le_trans cost le⟩

theorem combine {f g : Signal α} {n m : ℕ} (b : Bool)
    (a : Paid f n) (c : Paid g m) : Paid (joinAt b f g) (n+m) := by
  have flip : joinAt b f g = joinAt b g f := by
    funext x
    simp only [joinAt]
    cases f x <;> cases g x <;> cases b <;> decide
  rcases a with ⟨z, same⟩ | ⟨u, hu, pu⟩
  · by_cases hz : z = b
    · exact .inl ⟨b, fun x => if_pos ((same x).trans hz)⟩
    · have e : joinAt b f g = g := funext fun x => if_neg (by rw [same]; exact hz)
      rw [e]
      exact weaken c (by omega)
  rcases c with ⟨z, same⟩ | ⟨v, hv, pv⟩
  · rw [flip]
    by_cases hz : z = b
    · exact .inl ⟨b, fun x => if_pos ((same x).trans hz)⟩
    · have e : joinAt b g f = f := funext fun x => if_neg (by rw [same]; exact hz)
      rw [e]
      exact weaken (.inr ⟨u, hu, pu⟩ : Paid f n) (by omega)
  rcases Nat.le_total (u b).length (v b).length with h | h
  · exact shorter b u v hu hv pu pv h
  · rw [flip, Nat.add_comm]
    exact shorter b v u hv hu pv pu h

/-- Inductive judgment on formulas after substituting coordinates or constants. -/
inductive Formula (α : Type) : Signal α → ℕ → Prop where
  | bit (i : α) : Formula α (fun x => x i) 1
  | const (b : Bool) : Formula α (fun _ => b) 0
  | node {f g n m} (b : Bool) : Formula α f n → Formula α g m →
      Formula α (joinAt b f g) (n+m)

theorem force {f : Signal α} {n : ℕ} (tree : Formula α f n) :
    ∃ b s, Forces f b s ∧ s.length ≤ n.sqrt := by
  have pay : Paid f n := by
    induction tree with
    | bit i => exact .inr ⟨fun _ => [i], fun _ x hx => hx i (by simp), Nat.le_refl 1⟩
    | const b => exact .inl ⟨b, fun _ => rfl⟩
    | node b _ _ a c => exact combine b a c
  rcases pay with ⟨b, hc⟩ | ⟨s, hs, prod⟩
  · exact ⟨b, [], fun x _ => hc x, Nat.zero_le _⟩
  rcases Nat.le_total (s false).length (s true).length with h | h
  · exact ⟨false, _, hs false, Nat.le_sqrt.mpr (Nat.le_trans (Nat.mul_le_mul_left _ h) prod)⟩
  · exact ⟨true, _, hs true, Nat.le_sqrt.mpr (Nat.le_trans (Nat.mul_le_mul_right _ h) prod)⟩

#print axioms force
end FormulaReview
