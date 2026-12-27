import Std

/- A common infinite bit stream describes both the short word and every
   extension under consideration. U is the index of the right marker.
   A halted state is represented by a self-loop with both heads still. -/
namespace BreachGeometry

inductive Symbol where
  | left
  | right
  | bit (v : Bool)

structure Config (Q : Type) where
  state : Q
  x : Nat
  y : Nat

structure Action (Q : Type) where
  next : Q
  goX : Bool
  goY : Bool

variable {Q : Type} (δ : Q → Symbol → Symbol → Action Q) (w : Nat → Bool)

def scan (u i : Nat) : Symbol :=
  if i = 0 then .left else if i < u then .bit (w i) else .right

def advance (u i : Nat) (go : Bool) : Nat := min u (i + go.toNat)

def step (u : Nat) (c : Config Q) : Config Q :=
  let a := δ c.state (scan w u c.x) (scan w u c.y)
  ⟨a.next, advance u c.x a.goX, advance u c.y a.goY⟩

def gap (c : Config Q) := max (c.x - c.y) (c.y - c.x)

def peak (u : Nat) (c : Config Q) : Nat → Nat
  | 0 => gap c
  | t+1 => max (gap c) (peak u (step δ w u c) t)

private theorem bounds {i u : Nat} (hi : i ≤ u) (b : Bool) :
    i ≤ advance u i b ∧ advance u i b ≤ u := by
  unfold advance
  omega

private theorem region (u a t : Nat) (c : Config Q)
    (xlo : a ≤ c.x) (ylo : a ≤ c.y) (xhi : c.x ≤ u) (yhi : c.y ≤ u) :
    gap c ≤ peak δ w u c t ∧ peak δ w u c t ≤ u - a := by
  induction t generalizing c with
  | zero => simp only [peak, gap]; omega
  | succ t ih =>
    let d := δ c.state (scan w u c.x) (scan w u c.y)
    have bx := bounds xhi d.goX
    have by' := bounds yhi d.goY
    have h := ih (step δ w u c) (Nat.le_trans xlo bx.1)
      (Nat.le_trans ylo by'.1) bx.2 by'.2
    rw [peak]
    unfold gap at *
    omega

private theorem same {u v i : Nat} (h : u ≤ v) (hi : i < u) (b : Bool) :
    advance u i b = advance v i b := by
  unfold advance
  cases b <;> simp <;> omega

/-- Extending a word by k bits can never lower the observed maximum,
    even with a fixed time cutoff. It can raise it by at most k. -/
theorem comparePeak {u v : Nat} (h : u ≤ v) (t : Nat) (c : Config Q)
    (xhi : c.x ≤ u) (yhi : c.y ≤ u) :
    peak δ w u c t ≤ peak δ w v c t ∧
    peak δ w v c t ≤ peak δ w u c t + (v-u) := by
  induction t generalizing c with
  | zero => simp [peak]
  | succ t ih =>
    by_cases interior : c.x < u ∧ c.y < u
    · obtain ⟨hx, hy⟩ := interior
      have eq : step δ w u c = step δ w v c := by
        simp only [step, scan, if_pos hx, if_pos hy, if_pos (Nat.lt_of_lt_of_le hx h),
          if_pos (Nat.lt_of_lt_of_le hy h), same h hx, same h hy]
      let d := δ c.state (scan w u c.x) (scan w u c.y)
      have hrec := ih (step δ w u c) (bounds xhi d.goX).2 (bounds yhi d.goY).2
      simp only [peak, ← eq]
      omega
    · have a := region δ w u (min c.x c.y) (t+1) c
        (Nat.min_le_left _ _) (Nat.min_le_right _ _) xhi yhi
      have b := region δ w v (min c.x c.y) (t+1) c
        (Nat.min_le_left _ _) (Nat.min_le_right _ _) (Nat.le_trans xhi h) (Nat.le_trans yhi h)
      unfold gap at a b
      omega

def violation (q : Q) (f : Nat → Nat) (n : Nat) : Prop :=
  ∃ (bits : Nat → Bool) (t : Nat), f n < peak δ bits (n+1) ⟨q, 0, 0⟩ t

theorem plateau (q : Q) (f : Nat → Nat) {n m : Nat}
    (hle : n ≤ m) (flat : f n = f m) (bad : violation δ q f n) :
    violation δ q f m := by
  obtain ⟨bits, t, ht⟩ := bad
  refine ⟨bits, t, ?_⟩
  rw [← flat]
  exact Nat.lt_of_lt_of_le ht (comparePeak δ bits (Nat.succ_le_succ hle) t
    ⟨q, 0, 0⟩ (Nat.zero_le _) (Nat.zero_le _)).1

#print axioms comparePeak
#print axioms plateau
end BreachGeometry
