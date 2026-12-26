import Std

/- The OR special case of disjoint quota extraction. Each permission
   predicate is a size cap on a *single* positive cut on its own variables.
   Needed restrictions of the positive cuts are passed in explicitly. -/
namespace Direct

def Lower {X : Type} (allows : (X → Prop) → Prop) (f : X → Bool) (w : Nat) : Prop :=
  ∀ (r : X → Nat) (d : Nat), (∀ x, r x ≤ d) →
    (∀ i : Nat, allows (fun x => i ≤ 2*r x + (f x).toNat)) → w ≤ d

-- q is attained on a rejection at the zero setting of the second block.
-- cap bounds the original joint rank. The two parts consume disjoint
-- lengths q and cap-q, without increasing any cut size.
theorem split {X Y : Type} (A : (X → Prop) → Prop) (B : (Y → Prop) → Prop)
    (f : X → Bool) (g : Y → Bool) (u v : Nat) (left : Lower A f u)
    (right : Lower B g v) (r : X → Y → Nat) (cap : Nat) (bound : ∀ x y, r x y ≤ cap)
    (a : X) (z : Y) (off : f a = false) (zero : g z = false)
    (last : ∀ x, f x = false → r x z ≤ r a z)
    (up : ∀ y, r a z ≤ r a y)
    (bot : A (fun _ => False))
    (fst : ∀ i : Nat, A (fun x => i ≤ 2*r x z + (f x || g z).toNat))
    (snd : ∀ i : Nat, B (fun y => i ≤ 2*r a y + (f a || g y).toNat)) :
    u+v ≤ cap := by
  let q := r a z
  have hq : q ≤ cap := bound a z
  have low : u ≤ q := by
    apply left (fun x => min (r x z) q) q (fun x => Nat.min_le_right _ _)
    intro i
    by_cases small : i ≤ 2*q+1
    · have same : (fun x => i ≤ 2*min (r x z) q + (f x).toNat) =
          (fun x => i ≤ 2*r x z + (f x || g z).toNat) := by
        funext x
        apply propext
        have t : f x = false → r x z ≤ q := last x
        cases h : f x <;> simp [h, zero] at * <;> omega
      rw [same]
      exact fst i
    · have none : (fun x => i ≤ 2*min (r x z) q + (f x).toNat) =
          (fun _ => False) := by
        funext x
        apply propext
        cases f x <;> simp <;> omega
      rw [none]
      exact bot
  have high : v ≤ cap-q := by
    apply right (fun y => r a y - q) (cap-q)
      (fun y => Nat.sub_le_sub_right (bound a y) _)
    intro i
    have same : (fun y => i ≤ 2*(r a y-q) + (g y).toNat) =
          (fun y => i+2*q ≤ 2*r a y + (f a || g y).toNat) := by
      funext y
      apply propext
      have hy : q ≤ r a y := up y
      simp [off]
      omega
    rw [same]
    exact snd (i+2*q)
  omega

-- The pin uses 2K fair words. This arithmetic is for that shorter tape.
def residue (K v z : Nat) : Nat :=
  if 2*v+z < 2*K then 2*v+z else 2*v+z-2*K

def back (K v s : Nat) : Nat :=
  if 2*v ≤ s then s-2*v else s+2*K-2*v

theorem bij (K v z : Nat) (hv : v < K) (hz : z < 2*K) :
    residue K v z < 2*K ∧ back K v z < 2*K ∧
    back K v (residue K v z) = z ∧ residue K v (back K v z) = z := by
  unfold back residue
  split <;> split <;> split <;> split <;> omega

theorem switch (K v z f : Nat) (hv : v < K) (hz : z < 2*K) (bit : f ≤ 1) :
    let U := 2*v+z
    let e := K-1
    (2*(2*K)-e ≤ U+2*f ∨ (2*K-e ≤ U+2*f ∧ ¬2*K ≤ U)) ↔
    2*K-e ≤ residue K v z + 2*f := by
  dsimp
  unfold residue
  split <;> omega

-- An error on one occurs below the cut and on zero above it.
theorem cutoff (K f : Nat) (pos : 0 < K) (bit : f ≤ 1) :
    let first := 2*K-(K-1)-2*f
    first ≤ 2*K ∧ ((f=0 ∧ 2*K-first=K-1) ∨ (f=1 ∧ first=K-1)) := by
  dsimp
  omega
end Direct

#print axioms Direct.split
#print axioms Direct.bij
#print axioms Direct.switch
#print axioms Direct.cutoff
