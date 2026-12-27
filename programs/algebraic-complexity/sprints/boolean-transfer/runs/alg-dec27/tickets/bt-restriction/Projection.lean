import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi

/- A tile has ports D, external symbols A, private tags T, and leaf labels L.
The external tuple is already shared along grid edges. All pinned unused
coordinates and any unused alphabet codes have been eliminated. -/
namespace CommonRestriction

open Finset
open scoped Classical

variable {V D A T L : Type*}

abbrev Inside (V D A T L : Type*) :=
  (V → D → A × T) × (V → D → L)

def readPort (s : D → A × T) : D → A := fun i => (s i).1

def center (tag : V → (D → A) → D → T) (v : V) (a : D → A) :
    D → A × T := fun i => (a i, tag v a i)

@[simp] theorem read_center (tag : V → (D → A) → D → T) (v : V) (a : D → A) :
    readPort (center tag v a) = a := rfl

/-- Distinct logical rows occupy distinct physical coordinates. -/
theorem read_once (tag : V → (D → A) → D → T) (v : V) :
    Function.Injective (center tag v) :=
  Function.LeftInverse.injective (read_center tag v)

variable (tag : V → (D → A) → D → T) (leaf : V → D → A × T → L)

/-- Each center uses its selected tags. Each relay checks the external
symbol and sends the assigned leaf color for the received pair. -/
def valid (x : V → D → A) (y : Inside V D A T L) : Prop :=
  (∀ v, y.1 v = center tag v (readPort (y.1 v))) ∧
  (∀ v i, (y.1 v i).1 = x v i ∧ y.2 v i = leaf v i (y.1 v i))

def liftRows (x : V → D → A) : Inside V D A T L :=
  (fun v => center tag v (x v), fun v i => leaf v i (center tag v (x v) i))

theorem unique_lift (x : V → D → A) (y : Inside V D A T L) :
    valid tag leaf x y ↔ y = liftRows tag leaf x := by
  constructor
  · rintro ⟨hc, hr⟩
    have h (v : V) : y.1 v = center tag v (x v) := by
      have he : readPort (y.1 v) = x v := funext fun i => (hr v i).1
      exact (hc v).trans (congrArg (center tag v) he)
    refine Prod.ext (funext h) ?_
    funext v i
    exact (hr v i).2.trans (congrArg (fun s => leaf v i (s i)) (h v))
  · rintro rfl
    exact ⟨fun _ => rfl, fun _ _ => ⟨rfl, rfl⟩⟩

variable {I B R : Type*}

def chain (src dst : I → B) : List I → B → B → Prop
  | [], x, y => x = y
  | i :: rest, x, y => x = src i ∧ chain src dst rest (dst i) y

theorem follow (src dst : I → B) (step : I → B → B) (p : List I)
    (x y : B) (hp : chain src dst p x y) (h : ∀ i, step i (src i) = dst i) :
    p.foldl (fun b i => step i b) x = y := by
  induction p generalizing x with
  | nil => exact hp
  | cons i rest ih =>
    change x = src i ∧ chain src dst rest (dst i) y at hp
    rw [List.foldl_cons, hp.1, h i]
    exact ih (dst i) hp.2

/-- The query uses an arbitrary order of the sites. A prescribed trajectory
is shared across all retained rows of each site in this query. -/
structure Query (I B R : Type*) [One R] where
  order : List I
  initial : B
  final : B
  src : I → B
  dst : I → B
  out : B → R
  compatible : chain src dst order initial final
  accepts : out final = 1

variable {E : Type*} [Fintype V] [Fintype D] [Fintype A] [Fintype T]
    [Fintype L] [Fintype E] [CommSemiring R]

/-- An identity of sums, valid also in a formal polynomial semiring.
E indexes logical assignments. The same tag and leaf maps can be used
for any number of queries satisfying the displayed transition premise. -/
theorem projection (ports : E → V → D → A) (X : V → (D → A) → R)
    (q : Query I B R) (step : E → Inside V D A T L → I → B → B)
    (ok : ∀ e y, valid tag leaf (ports e) y →
      ∀ i, step e y i (q.src i) = q.dst i) :
    (∑ e : E, ∑ y : Inside V D A T L,
      if valid tag leaf (ports e) y then
        q.out (q.order.foldl (fun b i => step e y i b) q.initial) *
          ∏ v, X v (readPort (y.1 v))
      else 0) = ∑ e : E, ∏ v, X v (ports e v) := by
  refine sum_congr rfl (fun e _ => ?_)
  let y₀ := liftRows tag leaf (ports e)
  have hy : valid tag leaf (ports e) y₀ := (unique_lift tag leaf _ _).mpr rfl
  rw [sum_eq_single y₀]
  · rw [if_pos hy, follow q.src q.dst (step e y₀) q.order q.initial q.final
      q.compatible (ok e y₀ hy), q.accepts, one_mul]
    rfl
  · intro y _ hne
    exact if_neg (mt (unique_lift tag leaf _ _).mp hne)
  · simp

#print axioms read_once
#print axioms unique_lift
#print axioms projection

end CommonRestriction
