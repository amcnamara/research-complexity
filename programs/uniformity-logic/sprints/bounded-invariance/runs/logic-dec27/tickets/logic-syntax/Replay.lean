import Std

/- Input identities for the gap argument. A stream includes the current
   symbol at offset zero. On the physical tape head offsets are relative
   to the left endpoint at the start of replay. -/
namespace LagReplay

abbrev Stream (σ : Type) := Nat → σ

variable {σ Q : Type}

-- Given an earlier window, keep all symbols up to and including its
-- leader at base+g. Future observations of a given left/right head use
-- the same offsets as on the later input, even if the heads later cross.
theorem translate (earlier later : Stream σ) (base other g : Nat)
    (same : ∀ k, k ≤ g → earlier (base + k) = later (other + k)) :
    ∃ w : Stream σ,
      (∀ i, i ≤ base + g → w i = earlier i) ∧
      (∀ k, w (base + k) = later (other + k)) := by
  let w := fun i => if i ≤ base + g then earlier i else later (other + (i - base))
  refine ⟨w, ?_, ?_⟩
  · intro i hi
    exact if_pos hi
  · intro k
    unfold w
    split
    · exact same k (by omega)
    · rw [show base + k - base = k by omega]

-- A control step sees only the two current symbols. The last two
-- parameters give the proposed advances, in trailer/leader order.
abbrev Rule (Q σ : Type) := Q → σ → σ → Q → Nat → Nat → Prop

def trace (d : Rule Q σ) (q : Nat → Q) (p s : Nat → Nat) (n : Nat)
    (x y : Stream σ) : Prop :=
  ∀ t, t < n → d (q t) (x (p t)) (y (s t)) (q (t+1))
    (p (t+1) - p t) (s (t+1) - s t)

def forward (p : Nat → Nat) (n : Nat) : Prop :=
  p 0 = 0 ∧ ∀ t, t < n → p t ≤ p (t+1) ∧ p (t+1) ≤ p t + 1

theorem bounded (p : Nat → Nat) (n : Nat) (f : forward p n) :
    ∀ t, t ≤ n → p t ≤ t ∧ p t ≤ p n := by
  have mono : ∀ t u, t ≤ u → u ≤ n → p t ≤ p u := by
    intro t u h hu
    induction u with
    | zero =>
      have : t = 0 := by omega
      subst t
      omega
    | succ u ih =>
      by_cases e : t = u+1
      · subst t
        omega
      · have v := ih (by omega) (by omega)
        have z := (f.2 u (by omega)).1
        omega
  intro t ht
  refine ⟨?_, mono t n ht (Nat.le_refl _)⟩
  induction t with
  | zero => simp [f.1]
  | succ t ih =>
    have := ih (by omega)
    have step := (f.2 t (by omega)).2
    omega

-- A prescribed prefix through the exact number of trailer advances
-- suffices. Only the current leader symbol needs to be fixed.
theorem short (d : Rule Q σ) (q : Nat → Q) (p s : Nat → Nat)
    (n base g : Nat) (old x y : Stream σ)
    (fp : forward p n) (fs : forward s n) (small : n < g)
    (past : ∀ k, k ≤ p n → old (base + k) = x k)
    (front : old (base + g) = y 0)
    (run : trace d q p s n x y) :
    ∃ w : Stream σ,
      (∀ i, i ≤ base + g → w i = old i) ∧
      trace d q p s n (fun k => w (base + k)) (fun k => w (base + g + k)) ∧
      ∀ t, t ≤ n → w (base + p t) = x (p t) ∧ w (base + g + s t) = y (s t) ∧
        base + g + s t ≤ base + g + n := by
  let w := fun i => if i ≤ base + g then old i else y (i - (base + g))
  have obs : ∀ t, t ≤ n →
      w (base + p t) = x (p t) ∧ w (base + g + s t) = y (s t) ∧
        base + g + s t ≤ base + g + n := by
    intro t ht
    obtain ⟨u,v⟩ := bounded p n fp t ht
    have h := bounded s n fs t ht
    refine ⟨?_, ?_, by omega⟩
    · unfold w
      rw [if_pos (show base + p t ≤ base + g by omega)]
      exact past _ v
    · unfold w
      split
      · rw [show s t = 0 by omega, Nat.add_zero]
        exact front
      · rw [show base + g + s t - (base + g) = s t by omega]
  refine ⟨w, ?_, ?_, obs⟩
  · intro i hi
    exact if_pos hi
  · intro t ht
    have a := obs t (by omega)
    dsimp only
    rw [a.1, a.2.1]
    exact run t ht

#print axioms translate
#print axioms short

end LagReplay
