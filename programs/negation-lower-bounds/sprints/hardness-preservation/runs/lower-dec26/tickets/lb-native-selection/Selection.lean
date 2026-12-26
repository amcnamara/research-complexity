import Std

/- Integer consequences of a full-cube obstruction.  At index i the projection
   ranges over i through i+f.  The prefix p counts exceptional indices below i.
   The nonconstancy hypothesis is the only input from the matching bound. -/
namespace Selection

def Increasing (a : Nat → Nat) : Prop := ∀ i j, i ≤ j → a i ≤ a j

theorem jumps (a : Nat → Nat) (start width stop n : Nat)
    (step : ∀ i, start ≤ i → i + width ≤ stop → a i + 1 ≤ a (i + width))
    (fit : start + n * width ≤ stop) :
    a start + n ≤ a (start + n * width) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Nat.succ_mul, ← Nat.add_assoc start] at fit ⊢
    have prev := ih (by omega)
    have now := step (start + n * width) (by omega) fit
    omega

theorem flatPrefix (p : Nat → Nat) (hp : Increasing p)
    (start len : Nat) (few : p (start + len) < len) :
    ∃ i, start ≤ i ∧ i < start + len ∧ p i = p (i+1) := by
  by_cases h : ∃ i, start ≤ i ∧ i < start + len ∧ p i = p (i+1)
  · exact h
  have inc : ∀ i, start ≤ i → i + 1 ≤ start + len → p i + 1 ≤ p (i+1) := by
    intro i lo hi
    have weak := hp i (i+1) (by omega)
    have ne : p i ≠ p (i+1) := fun eq => h ⟨i, lo, by omega, eq⟩
    omega
  have := jumps p start 1 (start + len) len inc (by simp)
  simp only [Nat.mul_one] at this
  omega

variable {A : Type} {g p : Nat → Nat} {f H : Nat}
  {value : Nat → A → Nat} {wt : A → Nat}

def Nonconstant (v : Nat → A → Nat) (f H : Nat) : Prop :=
  ∀ i, i + f < H → ∃ x y, v i x ≠ v i y

def Agrees (v : Nat → A → Nat) (wt : A → Nat) (g p : Nat → Nat) (f H : Nat) : Prop :=
  ∀ i x, i + f < H →
    p (i + wt x) = p (i + wt x + 1) → v i x = g (i + wt x)

theorem forced (hg : Increasing g)
    (range : ∀ x, wt x ≤ f) (nc : Nonconstant value f H)
    (agree : Agrees value wt g p f H) (i : Nat) (hi : i + f < H)
    (clean : ∀ j, i ≤ j → j ≤ i+f → p j = p (j+1)) :
    g i + 1 ≤ g (i+f) := by
  by_cases done : g i + 1 ≤ g (i+f)
  · exact done
  have const : ∀ x, value i x = g i := by
    intro x
    have := range x
    rw [agree i x hi (clean (i + wt x) (by omega) (by omega))]
    have lo := hg i (i + wt x) (by omega)
    have high := hg (i + wt x) (i+f) (by omega)
    omega
  obtain ⟨x, y, hxy⟩ := nc i hi
  exact False.elim (hxy ((const x).trans (const y).symm))

theorem noSplits (hg : Increasing g)
    (range : ∀ x, wt x ≤ f) (nc : Nonconstant value f H)
    (agree : Agrees value wt g (fun _ => 0) f H)
    (n : Nat) (fit : n * f < H) :
    g 0 + n ≤ g (H-1) := by
  have step : ∀ i, 0 ≤ i → i + f ≤ H - 1 → g i + 1 ≤ g (i+f) := by
    intro i _ hi
    exact forced hg range nc agree i
      (by omega) (by intros; rfl)
  have jump := jumps g 0 f (H-1) n step (by omega)
  exact Nat.le_trans jump (hg _ _ (by omega))

theorem splitCost (hg : Increasing g) (hp : Increasing p)
    (range : ∀ x, wt x ≤ f) (nc : Nonconstant value f H)
    (agree : Agrees value wt g p f H)
    (n h sy sx : Nat) (fit : 2*h + n*(f+1) ≤ H) (few : p H < h)
    (lower : ∀ i, i < h → p i = p (i+1) → sy ≤ g i)
    (upper : ∀ i, H-h ≤ i → i < H → p i = p (i+1) → g i ≤ sx) :
    sy + n ≤ sx + p H := by
  obtain ⟨u, _, hu, cu⟩ := flatPrefix p hp 0 h
    (Nat.lt_of_le_of_lt (hp _ H (by omega)) few)
  obtain ⟨v, hv, hv', cv⟩ := flatPrefix p hp (H-h) h
    (Nat.lt_of_le_of_lt (hp _ H (by omega)) few)
  have first := lower u (by omega) cu
  have last := upper v hv (by omega) cv
  let a := fun i => g i + p i
  have step : ∀ i, h ≤ i → i + (f+1) ≤ H-h → a i + 1 ≤ a (i + (f+1)) := by
    intro i _ hi
    have gp := hg i (i+(f+1)) (by omega)
    have pp := hp i (i+(f+1)) (by omega)
    dsimp [a]
    by_cases bad : p i < p (i+(f+1))
    · omega
    have clean : ∀ j, i ≤ j → j ≤ i+f → p j = p (j+1) := by
      intro j lo high
      have h1 := hp i j lo
      have h2 := hp j (j+1) (by omega)
      have h3 := hp (j+1) (i+(f+1)) (by omega)
      omega
    have gain := forced hg range nc agree i (by omega) clean
    have g' := hg (i+f) (i+(f+1)) (by omega)
    omega
  have paid := jumps a h (f+1) (H-h) n step (by omega)
  dsimp [a] at paid
  have a1 := hg u h (by omega)
  have a2 := hg (h+n*(f+1)) v (by omega)
  have a3 := hp (h+n*(f+1)) H (by omega)
  omega

#print axioms Selection.jumps
#print axioms Selection.flatPrefix
#print axioms Selection.forced
#print axioms Selection.noSplits
#print axioms Selection.splitCost
end Selection
