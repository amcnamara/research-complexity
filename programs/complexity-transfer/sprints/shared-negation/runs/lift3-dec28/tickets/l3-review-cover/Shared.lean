import Std

/-! The start is a parameter of the whole computation. In particular the
recursive calls have no selector that could change it. -/
namespace CoverReview

section Window

variable {X I : Type}
variable (live good : X → Prop) (rank : X → Nat)
variable (cut : X → I → X) (combine : X → (I → Prop) → Prop)

def run (a : Nat) : Nat → X → Prop
  | 0, x => live x ∧ a ≤ rank x
  | w+1, x => live x ∧ a ≤ rank x ∧
      (a + (w+1) ≤ rank x ∨ combine x (fun i => run a w (cut x i)))

/-- The positive slots of the signed circuit are fixed by x. Only the
negative slots vary in the order hypothesis. -/
theorem window (neg : X → I → Prop)
    (exactSlots : ∀ x, live x → (combine x (neg x) ↔ good x))
    (mono : ∀ x (u v : I → Prop), (∀ i, u i → v i) → combine x u → combine x v)
    (same : ∀ x i, neg x i → cut x i = x)
    (loss : ∀ x i, ¬ neg x i → live (cut x i) → rank (cut x i) < rank x)
    (down : ∀ x i, good (cut x i) → good x)
    (a w : Nat) (x : X) :
    run live rank cut combine a w x ↔
      live x ∧ a ≤ rank x ∧ (a + w ≤ rank x ∨ good x) := by
  induction w generalizing x with
  | zero =>
    rw [run, Nat.add_zero]
    exact ⟨fun h => ⟨h.1, h.2, .inl h.2⟩, fun h => ⟨h.1, h.2.1⟩⟩
  | succ w ih =>
    rw [run]
    constructor
    · rintro ⟨hx, lo, result⟩
      refine ⟨hx, lo, ?_⟩
      by_cases high : a + (w+1) ≤ rank x
      · exact .inl high
      right
      apply Classical.byContradiction
      intro bad
      apply bad
      apply (exactSlots x hx).mp
      refine mono x _ _ ?_ (result.resolve_left high)
      intro i child
      apply Classical.byContradiction
      intro outside
      obtain ⟨alive, _, upper | valid⟩ := (ih _).mp child
      · have := loss x i outside alive
        omega
      · exact bad (down x i valid)
    · rintro ⟨hx, lo, result⟩
      refine ⟨hx, lo, ?_⟩
      rcases result with high | valid
      · exact .inl high
      right
      refine mono x _ _ ?_ ((exactSlots x hx).mpr valid)
      intro i inside
      rw [same x i inside]
      exact (ih x).mpr ⟨hx, lo, .inr valid⟩

end Window

def pick (n : Nat) := 2*n - 1

def cost (z q c h n : Nat) : Nat → Nat
  | 0 => z + pick n + 1
  | w+1 => z + 2*pick n + 3 + q + c + h * cost z q c h n w

/-- The part of one tree independent of the number of selector leaves. -/
def fixedPart (z q c h : Nat) : Nat → Nat
  | 0 => z
  | w+1 => z + 1 + q + c + h * fixedPart z q c h w

theorem doubled (z q c h n w : Nat) (hn : 1 ≤ n) :
    cost z q c h n w + cost z q c h n w =
      cost z q c h (2*n) w + fixedPart z q c h w := by
  induction w with
  | zero =>
    simp only [cost, pick, fixedPart]
    omega
  | succ w ih =>
    have eq := congrArg (fun t => h*t) ih
    simp only [Nat.mul_add] at eq
    simp only [cost, pick, fixedPart]
    omega

def copies (x z q c h n w : Nat) :=
  2 * (x + 4*(n-1) + cost z q c h n w + pick n + 2) + 1

def joint (x z q c h n w : Nat) :=
  x + 4*(2*n-1) + cost z q c h (2*n) w + 5

theorem savings (x z q c h n w : Nat) (hn : 2 ≤ n) :
    copies x z q c h n w =
      joint x z q c h n w + x + fixedPart z q c h w + (4*n-6) ∧
    joint x z q c h n w < copies x z q c h n w := by
  have := doubled z q c h n w (by omega)
  unfold copies joint pick
  omega

#print axioms window
#print axioms savings
end CoverReview
