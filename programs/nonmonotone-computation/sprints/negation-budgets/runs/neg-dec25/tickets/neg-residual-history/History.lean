import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Nat.Basic
import Mathlib.Order.Monotone.Basic

namespace HallHistory
open Finset

variable {X I : Type} [Preorder X]

/-- Positive conjunction over the observation bits true at the chosen top. -/
def marker (F : X → I → Prop) (B x : X) : Prop := ∀ i, F B i → F x i

theorem markerEq {F : X → I → Prop} (m : Monotone F) {B x : X} (h : x ≤ B) :
    marker F B x ↔ F x = F B := by
  constructor
  · intro hm
    exact le_antisymm (m h) hm
  · intro e i
    rw [e]
    exact fun h' => h'

/-- Semantic claim on the ideal only. This also admits supplied replies that
    were increasing just at equal observation vectors. -/
theorem clipMono {F : X → I → Prop} (m : Monotone F) {f : X → Prop}
    (localMono : ∀ x y, x ≤ y → F x = F y → f x → f y)
    {B x y : X} (h : x ≤ y) (u : y ≤ B) :
    marker F B x ∧ f x → marker F B y ∧ f y := by
  rintro ⟨hx, fx⟩
  have hy : marker F B y := fun i t => m h i (hx i t)
  exact ⟨hy, localMono x y h (((markerEq m (h.trans u)).mp hx).trans
    ((markerEq m u).mp hy).symm) fx⟩

/-- Remaining history budget and the final word form a decreasing potential.
    At a strict history step the new word may be completely arbitrary. -/
theorem step {R a b r s : ℕ} (hs : s < R)
    (ordered : b < a ∨ (b = a ∧ s ≤ r)) :
    b * R + s + (if (b < a ∨ s < r) then 1 else 0) ≤ a * R + r := by
  rcases ordered with hab | ⟨e,h⟩
  · have z := Nat.mul_le_mul_right R hab
    change (b + 1) * R ≤ a * R at z
    rw [Nat.add_mul, one_mul] at z
    split <;> omega
  · subst b
    split <;> omega

theorem markBound (a r : ℕ → ℕ) (R C t : ℕ) (initial : a 0 ≤ C)
    (word : ∀ i, r i < R)
    (ordered : ∀ i, a (i+1) < a i ∨ (a (i+1) = a i ∧ r (i+1) ≤ r i)) :
    (∑ i ∈ range t, if a (i+1) < a i ∨ r (i+1) < r i then 1 else 0) <
      (C + 1) * R := by
  suffices extra : ∀ k : ℕ,
      (∑ i ∈ range k, if a (i+1) < a i ∨ r (i+1) < r i then 1 else 0) +
        (a k * R + r k) ≤ a 0 * R + r 0 by
    have h := extra t
    have h0 := Nat.mul_le_mul_right R initial
    have r0 := word 0
    rw [Nat.add_mul, one_mul]
    omega
  intro k
  induction k with
  | zero => simp
  | succ k ih =>
    rw [sum_range_succ]
    have u := step (word (k+1)) (ordered k)
    omega

/-- A normalized section carrying all cheap cuts cannot fit the inherited
    lower and upper spans into less than their sum. -/
theorem widthStep {A : Type} (yes no : A → Prop)
    (cheap : (A → Prop) → Prop)
    (hard : ∀ f, cheap f → (∀ x, yes x → f x) → (∀ x, no x → ¬ f x) → False)
    (mid : A → ℕ) (cuts : ∀ k, cheap (fun x => k ≤ mid x))
    (lo hi width : ℕ) (left : ∀ x, yes x → lo ≤ mid x)
    (right : ∀ x, no x → mid x + hi ≤ width) : lo + hi ≤ width := by
  by_contra bad
  apply hard _ (cuts lo) left
  intro x hx
  have h := right x hx
  change ¬ lo ≤ mid x
  omega

/-- Condition on odd lengths in the recursion expressed directly at the
    zero set of its even-length bit. -/
def commonZero (t : X → ℕ) (f : X → Prop) : Prop :=
  ∀ x y, x ≤ y → ¬ f x → ¬ f y → t x = t y

theorem zeroInterval {t : X → ℕ} (mt : Monotone t) (P : ℕ → Prop)
    (hz : commonZero t (fun x => P (t x))) {x y z : X} (a : x ≤ y) (b : y ≤ z)
    (u : ¬ P (t x)) (v : ¬ P (t z)) : ¬ P (t y) := by
  have e := hz x z (a.trans b) u v
  have e' : t x = t y := le_antisymm (mt a) ((mt b).trans (le_of_eq e.symm))
  rwa [← e']

/-- Any increasing map g, with a least input, giving an increasing
    nonconstant output leaves a single cut. -/
theorem projection {A : Type} [Preorder A] [OrderBot A] {g : A → X}
    (mg : Monotone g) {t : X → ℕ} (mt : Monotone t) (P : ℕ → Prop)
    (hz : commonZero t (fun x => P (t x)))
    (mf : Monotone (fun x => P (t (g x)))) :
    (∀ x, P (t (g x))) ∨ ∀ x, P (t (g x)) ↔ t (g ⊥) < t (g x) := by
  by_cases b : P (t (g ⊥))
  · exact Or.inl (fun x => mf bot_le b)
  right
  intro x
  have h : g ⊥ ≤ g x := mg bot_le
  constructor
  · intro p
    exact lt_of_le_of_ne (mt h) (fun e => b (e.symm ▸ p))
  · intro u
    by_contra v
    exact (ne_of_lt u) (hz _ _ h b v)


/-- At an odd output the parent exposes a child of odd output.
    'a', 'p', 'q', 's' are the four Boolean guards at one point. -/
def joint (d l r : ℕ) (a p q s : Bool) : ℕ :=
  if a then d + (if s then d else if q then r else 0)
  else if p then l else 0

theorem exposes {d l r : ℕ} {a p q s : Bool} (e : d % 2 = 0)
    (odd : ¬ joint d l r a p q s % 2 = 0) :
    (a = false ∧ p = true ∧ l % 2 ≠ 0 ∧ joint d l r a p q s = l) ∨
    (a = true ∧ q = true ∧ s = false ∧ r % 2 ≠ 0 ∧ joint d l r a p q s = d + r) := by
  cases a <;> cases p <;> cases q <;> cases s <;> simp [joint] at odd ⊢ <;> omega

/-- Comparable zeros of the even-length output have the same prefix
    length. Only one cross-exposure direction needs the Hall condition. -/
theorem oddStep {d : ℕ} (e : d % 2 = 0)
    (a p q s : X → Bool) (ma : Monotone a)
    (incompat : ∀ x y, x ≤ y → a x = false → p x = true →
      q y = true → s y = false → False)
    (l r : X → ℕ)
    (hl : commonZero l (fun x => l x % 2 = 0))
    (hr : commonZero r (fun x => r x % 2 = 0)) :
    let t := fun x => joint d (l x) (r x) (a x) (p x) (q x) (s x)
    commonZero t (fun x => t x % 2 = 0) := by
  intro t x y xy z w
  dsimp [t] at z w ⊢
  rcases exposes e z with ⟨xa,xp,xl,tx⟩ | ⟨xa,xq,xs,xr,tx⟩ <;>
    rcases exposes e w with ⟨ya,yp,yl,ty⟩ | ⟨ya,yq,ys,yr,ty⟩
  · rw [tx, ty, hl x y xy xl yl]
  · exact (incompat x y xy xa xp yq ys).elim
  · have h := ma xy
    rw [xa, ya] at h
    exact (show ¬ (true ≤ false) by decide) h |>.elim
  · rw [tx, ty, hr x y xy xr yr]


/-- A saturated vector must agree with the top on all yes sections, and
    with the bottom on all no sections, unless one extra change fits.
    Unlike widthStep this uses no computed scalar thresholds. -/
theorem heightStep {A : Type} (yes no : A → Prop)
    (cheap : (A → Prop) → Prop)
    (hard : ∀ f, cheap f → (∀ x, yes x → f x) → (∀ x, no x → ¬ f x) → False)
    (mid : A → I → Prop) (ports : ∀ i, cheap (fun x => mid x i))
    (bot top : I → Prop) (diff : ∃ i, top i ∧ ¬ bot i)
    (child parent : ℕ)
    (left : ∀ x, yes x → mid x ≠ top → child + 1 ≤ parent)
    (right : ∀ x, no x → mid x ≠ bot → child + 1 ≤ parent) :
    child + 1 ≤ parent := by
  by_contra bad
  rcases diff with ⟨i, hit, miss⟩
  apply hard _ (ports i)
  · intro x h
    have he : mid x = top := by
      by_contra hne
      exact bad (left x h hne)
    exact he.symm ▸ hit
  · intro x h
    have he : mid x = bot := by
      by_contra hne
      exact bad (right x h hne)
    exact he.symm ▸ miss

/-- Five phases of the ordinary rank table, in their forced order. -/
inductive Phase where
  | start | lower | middle | upper | stop

namespace Phase

def pos : Phase → ℕ
  | start => 0
  | lower => 1
  | middle => 2
  | upper => 3
  | stop => 4

def lengthAt (d l r : ℕ) : Phase → ℕ
  | start => 0
  | lower => l
  | middle => d
  | upper => d + r
  | stop => 2*d

def rankAt (h v l r : ℕ) : Phase → ℕ
  | start => 0
  | lower => l
  | middle => v
  | upper => 1 + r
  | stop => 1 + h

/-- At an exposed lower child v=h. At an exposed upper child v=1. -/
def legal (h v : ℕ) (p : Phase) : Prop :=
  1 ≤ v ∧ v ≤ h ∧ (p = lower → v = h) ∧ (p = upper → v = 1)

def fits (d h t r : ℕ) : Prop :=
  t ≤ d ∧ r ≤ h ∧ (r = 0 → t = 0) ∧ (r = h → t = d)

theorem parentCorners {d h v l r a b : ℕ} {p : Phase}
    (ok : legal h v p) (L : fits d h l a) (R : fits d h r b) :
    fits (2*d) (h+1) (lengthAt d l r p) (rankAt h v a b p) := by
  cases p <;> simp [lengthAt, rankAt, legal, fits] at * <;> omega

theorem parentOrder {d h v w l r a b ll rr aa bb : ℕ} {p q : Phase}
    (ord : pos p ≤ pos q) (ok : legal h v p) (ok' : legal h w q)
    (inc : v ≤ w) (sep : p = lower → q ≠ upper)
    (L : fits d h l a) (R : fits d h r b)
    (L' : fits d h ll aa) (R' : fits d h rr bb)
    (left : a ≤ aa ∧ (a = aa → l = ll))
    (right : b ≤ bb ∧ (b = bb → r = rr)) :
    rankAt h v a b p ≤ rankAt h w aa bb q ∧
      (rankAt h v a b p = rankAt h w aa bb q →
        lengthAt d l r p = lengthAt d ll rr q) := by
  cases p <;> cases q <;> simp [pos, lengthAt, rankAt, legal, fits] at * <;> omega

end Phase

#print axioms heightStep
#print axioms Phase.parentCorners
#print axioms Phase.parentOrder
#print axioms exposes
#print axioms oddStep
#print axioms markerEq
#print axioms clipMono
#print axioms step
#print axioms markBound
#print axioms widthStep
#print axioms zeroInterval
#print axioms projection

end HallHistory
