/- Summing complementary query tests over disjoint cuts of a finite orbit.
   The graph-theoretic construction of the cuts is in necessity.md. -/
import Std

namespace PathDensity

variable {X Y : Type}

def total (xs : List X) (f : X → Nat) := (xs.map f).sum

private theorem const_total (xs : List X) (n : Nat) :
    total xs (fun _ => n) = n * xs.length := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    simp only [total, List.map_cons, List.sum_cons, List.length_cons, Nat.mul_succ] at *
    omega

private theorem join (xs ys : List X) (f : X → Nat) :
    total (xs ++ ys) f = total xs f + total ys f := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    change f x + total (xs ++ ys) f = f x + total xs f + total ys f
    rw [ih, Nat.add_assoc]

private theorem add (xs : List X) (f g : X → Nat) :
    total xs (fun x => f x + g x) = total xs f + total xs g := by
  induction xs with
  | nil => rfl
  | cons x xs ih => simp only [total, List.map_cons, List.sum_cons] at *; omega

private theorem mono (xs : List X) (f g : X → Nat)
    (h : ∀ x ∈ xs, f x ≤ g x) : total xs f ≤ total xs g := by
  induction xs with
  | nil => exact Nat.le_refl _
  | cons x xs ih =>
    simp only [total, List.map_cons, List.sum_cons]
    exact Nat.add_le_add (h x (by simp)) (ih (fun y hy => h y (by simp [hy])))

private theorem scale (xs : List X) (d : Nat) (f : X → Nat) :
    total xs (fun x => d * f x) = d * total xs f := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    simp only [total, List.map_cons, List.sum_cons, Nat.mul_add] at *
    rw [ih]

private theorem commute (xs : List X) (ys : List Y) (f : X → Y → Nat) :
    total xs (fun x => total ys (f x)) = total ys (fun y => total xs (fun x => f x y)) := by
  induction xs with
  | nil => change 0 = total ys (fun _ => 0); simp [const_total]
  | cons x xs ih =>
    change total ys (f x) + total xs (fun z => total ys (f z)) =
      total ys (fun y => f x y + total xs (fun z => f z y))
    rw [ih, add]

structure Slot (X : Type) where
  left : X
  right : X
  on10 : Bool
  on01 : Bool

def hit (s : Slot X) (f : X → Bool) : Nat :=
  match f s.left, f s.right with
  | true, false => s.on10.toNat
  | false, true => s.on01.toNat
  | _, _ => 0

def charge (s : Slot X) (f : X → Bool) := hit s f + hit s (fun x => !(f x))

def bill (es : List (Slot X)) (f : X → Bool) := total es (fun s => charge s f)

theorem complementary (s : Slot X) (f : X → Bool) :
    charge s f = if f s.left = f s.right then 0 else s.on10.toNat + s.on01.toNat := by
  unfold charge hit
  cases hl : f s.left <;> cases hr : f s.right <;> simp [hl, hr, Nat.add_comm]

theorem complementary_total (es : List (Slot X)) (f : X → Bool) :
    bill es f = total es (fun s => hit s f) + total es (fun s => hit s (fun x => !(f x))) :=
  add es _ _

/-- At most one of the branch indicators can be true at each point. -/
def Disjoint (fs : List (X → Bool)) := ∀ x, total fs (fun f => (f x).toNat) ≤ 1

private theorem charge_cap (fs : List (X → Bool)) (hd : Disjoint fs) (s : Slot X) :
    total fs (charge s) ≤ 2 * (s.on10.toNat + s.on01.toNat) := by
  let w := s.on10.toNat + s.on01.toNat
  have h := mono fs (charge s)
    (fun f => w * ((f s.left).toNat + (f s.right).toNat)) (by
      intro f _
      rw [complementary]
      cases hl : f s.left <;> cases hr : f s.right <;> simp [hl, hr, w])
  rw [scale, add] at h
  apply Nat.le_trans h
  rw [Nat.mul_comm 2]
  exact Nat.mul_le_mul_left w (Nat.add_le_add (hd s.left) (hd s.right))

def TreeCut (fs : List (X → Bool)) (center : X → Bool) (s : Slot X) :=
  (∀ f ∈ fs, f s.left = f s.right) ∨
    ((center s.left ≠ center s.right) ∧
     ((∀ f ∈ fs, f s.left = false) ∨ (∀ f ∈ fs, f s.right = false)))

private theorem tree_cap (fs : List (X → Bool)) (center : X → Bool) (hd : Disjoint fs)
    (s : Slot X) (ht : TreeCut fs center s) :
    total fs (charge s) ≤ charge s center := by
  let w := s.on10.toNat + s.on01.toNat
  rcases ht with same | ⟨diff, side⟩
  · have h := mono fs (charge s) (fun _ => 0) (by
      intro f hf
      simp [complementary, same f hf])
    apply Nat.le_trans h
    simp [const_total]
  · rw [complementary, if_neg diff]
    have h (x : X) (e : ∀ f ∈ fs, charge s f ≤ w * (f x).toNat) :
        total fs (charge s) ≤ w := by
      have h' := mono fs (charge s) (fun f => w * (f x).toNat) e
      rw [scale] at h'
      exact Nat.le_trans h' (by simpa using Nat.mul_le_mul_left w (hd x))
    rcases side with l | r
    · apply h s.right
      intro f hf
      simp only [complementary, l f hf]
      cases f s.right <;> simp [w]
    · apply h s.left
      intro f hf
      simp only [complementary, r f hf]
      cases f s.left <;> simp [w]

/-- Extra slots can cross two branch cuts, with complementary cost at most two
    per cut. Tree slots that cross a branch must be charged to the center. -/
theorem centroid_budget (fs : List (X → Bool)) (center : X → Bool)
    (tree extra : List (Slot X)) (hd : Disjoint fs)
    (ht : ∀ s ∈ tree, TreeCut fs center s) :
    total fs (bill (tree ++ extra)) ≤ bill (tree ++ extra) center + 4 * extra.length := by
  have t := mono tree (fun s => total fs (charge s)) (fun s => charge s center)
    (fun s hs => tree_cap fs center hd s (ht s hs))
  have e := mono extra (fun s => total fs (charge s)) (fun _ => 4) (by
    intro s _
    apply Nat.le_trans (charge_cap fs hd s)
    cases s.on10 <;> cases s.on01 <;> simp)
  rw [const_total] at e
  unfold bill
  rw [← commute (tree ++ extra) fs (fun s f => charge s f)]
  rw [join, join]
  exact Nat.le_trans (Nat.add_le_add t e) (Nat.add_le_add_right (Nat.le_add_right _ _) _)

theorem excess (fs : List (X → Bool)) (center : X → Bool)
    (tree extra : List (Slot X)) (hd : Disjoint fs)
    (ht : ∀ s ∈ tree, TreeCut fs center s) (mass : (X → Bool) → Nat)
    (d lo hi : Nat)
    (hl : ∀ f ∈ fs, lo * mass f ≤ d * bill (tree ++ extra) f)
    (hu : d * bill (tree ++ extra) center ≤ hi) :
    lo * total fs mass ≤ hi + d * (4 * extra.length) := by
  have h := mono fs (fun f => lo * mass f) (fun f => d * bill (tree ++ extra) f) hl
  rw [scale, scale] at h
  have g := Nat.mul_le_mul_left d (centroid_budget fs center tree extra hd ht)
  rw [Nat.mul_add] at g
  exact Nat.le_trans h (Nat.le_trans g (Nat.add_le_add_right hu _))

#print axioms complementary
#print axioms complementary_total
#print axioms centroid_budget
#print axioms excess
end PathDensity

/- Projection bounds in slack.md. These use the same finite sums as the cuts. -/
namespace PathDensity
variable {X : Type} [DecidableEq X]

def Covers (xs ys : List X) (p : X → X) (T : Nat) :=
  (∀ x ∈ xs, p x ∈ ys) ∧ (∀ y ∈ ys, total xs (fun x => if p x = y then 1 else 0) ≤ T)

private theorem occurs (ys : List X) (f : X → Nat) (z : X) (hz : z ∈ ys) :
    f z ≤ total ys (fun y => f y * (if z = y then 1 else 0)) := by
  induction ys with
  | nil => simp at hz
  | cons y ys ih =>
    change f z ≤ f y * (if z = y then 1 else 0) + total ys _
    rcases List.mem_cons.mp hz with h | h
    · subst y
      simp
    · exact Nat.le_trans (ih h) (Nat.le_add_left _ _)

/-- A comparison charged once per preimage pays at most the fibre bound. -/
theorem pullback (xs ys : List X) (p : X → X) (T : Nat)
    (hp : Covers xs ys p T) (f : X → Nat) :
    total xs (fun x => f (p x)) ≤ T * total ys f := by
  have h := mono xs (fun x => f (p x))
    (fun x => total ys (fun y => f y * (if p x = y then 1 else 0)))
    (fun x hx => occurs ys f (p x) (hp.1 x hx))
  rw [commute] at h
  apply Nat.le_trans h
  rw [← scale]
  apply mono
  intro y hy
  rw [scale, Nat.mul_comm T]
  exact Nat.mul_le_mul_left _ (hp.2 y hy)

def changeAt (f : X → Bool) (R : X → X) (z : X) := (f z != f (R z)).toNat

private theorem via (a b c d : Bool) :
    (a != d).toNat ≤ (a != b).toNat + (b != c).toNat + (d != c).toNat := by
  cases a <;> cases b <;> cases c <;> cases d <;> decide

/-- The paths to marked vertices and one majority bit per grid control W_i. -/
theorem projection_cost (xs marked : List X) (q R : X → X) (f majority : X → Bool)
    (T C H B : Nat) (hq : Covers xs marked q T) (hR : Covers xs marked R T)
    (same : ∀ z ∈ xs, majority (q z) = majority (R z))
    (chains : total xs (changeAt f q) ≤ T * C)
    (hubs : total marked (fun y => (f y != majority y).toNat) ≤ B * H) :
    total xs (changeAt f R) ≤ T*C + 2*(T*(B*H)) := by
  let m := fun y => (f y != majority y).toNat
  have h := mono xs (changeAt f R)
    (fun z => changeAt f q z + m (q z) + m (R z)) (by
      intro z hz
      simp only [changeAt, m, same z hz]
      exact via _ _ _ _)
  rw [add, add] at h
  have u := Nat.le_trans (pullback xs marked q T hq m) (Nat.mul_le_mul_left T hubs)
  have v := Nat.le_trans (pullback xs marked R T hR m) (Nat.mul_le_mul_left T hubs)
  exact Nat.le_trans h (Nat.le_trans (Nat.add_le_add (Nat.add_le_add chains u) v) (by omega))

private theorem perm_sum (xs ys : List Nat) (p : xs.Perm ys) : xs.sum = ys.sum := by
  induction p with
  | nil => rfl
  | cons _ _ ih => simp [ih]
  | swap => simp only [List.sum_cons]; omega
  | trans _ _ ih jh => exact Eq.trans ih jh

/-- Compare first on representatives for a permutation commuting with R. -/
theorem outside_cost (xs reps : List X) (R σ : X → X) (f : X → Bool)
    (T : Nat) (hR : Covers xs reps R T) (perm : (xs.map σ).Perm xs)
    (comm : ∀ z ∈ xs, σ (R z) = R (σ z)) :
    total xs (changeAt f σ) ≤ 2 * total xs (changeAt f R) + T * total reps (changeAt f σ) := by
  have h := mono xs (changeAt f σ)
    (fun z => changeAt f R z + changeAt f σ (R z) + changeAt f R (σ z)) (by
      intro z hz
      simp only [changeAt, comm z hz]
      exact via _ _ _ _)
  have reindex : total xs (fun z => changeAt f R (σ z)) = total xs (changeAt f R) := by
    simpa [total, List.map_map, Function.comp_def] using perm_sum _ _ (perm.map (changeAt f R))
  rw [add, add, reindex] at h
  have middle := pullback xs reps R T hR (changeAt f σ)
  omega

#print axioms pullback
#print axioms projection_cost
#print axioms outside_cost
end PathDensity
