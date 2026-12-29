/- A finite product bound for false positives of a rectangle.
   No assumptions on how its two parts are interleaved. -/
import Std
set_option autoImplicit false
namespace Errors

variable {A B Y : Type}

def pairs (xs : List A) (ys : List B) : List (A × B) :=
  xs.flatMap (fun x => ys.map (fun y => (x,y)))

theorem pair_mem (xs : List A) (ys : List B) (x : A) (y : B) :
    (x,y) ∈ pairs xs ys ↔ x ∈ xs ∧ y ∈ ys := by
  simp [pairs, List.mem_flatMap, List.mem_map]

theorem pair_len (xs : List A) (ys : List B) :
    (pairs xs ys).length = xs.length * ys.length := by
  induction xs with
  | nil => simp [pairs]
  | cons x xs ih =>
    rw [show pairs (x :: xs) ys = ys.map (fun y => (x,y)) ++ pairs xs ys by
          simp [pairs]]
    simp [ih, Nat.succ_mul, Nat.add_comm]

theorem pair_nodup {xs : List A} {ys : List B} (hx : xs.Nodup) (hy : ys.Nodup) :
    (pairs xs ys).Nodup := by
  induction xs with
  | nil => simp [pairs]
  | cons x xs ih =>
    obtain ⟨fresh, tail⟩ := List.nodup_cons.mp hx
    rw [show pairs (x :: xs) ys = ys.map (fun y => (x,y)) ++ pairs xs ys by
          simp [pairs]]
    apply List.pairwise_append.mpr
    refine ⟨List.Pairwise.map _ ?_ hy, ih tail, ?_⟩
    · intro a b h e
      exact h (congrArg Prod.snd e)
    · intro a ha b hb eq
      obtain ⟨y, _, rfl⟩ := List.mem_map.mp ha
      subst b
      exact fresh ((pair_mem xs ys x y).mp hb).1

theorem length_le (xs ys : List A) (hx : xs.Nodup) (sub : ∀ a ∈ xs, a ∈ ys) :
    xs.length ≤ ys.length := by
  classical
  induction xs generalizing ys with
  | nil => simp
  | cons x xs ih =>
    have mem : x ∈ ys := sub x (by simp)
    obtain ⟨fresh, tail⟩ := List.nodup_cons.mp hx
    have bound : xs.length ≤ (ys.erase x).length := by
      apply ih _ tail
      intro a ha
      have ne : a ≠ x := by
        rintro rfl
        exact fresh ha
      exact (List.mem_erase_of_ne ne).mpr (sub a (List.mem_cons_of_mem x ha))
    rw [List.length_erase_of_mem mem] at bound
    have pos : 0 < ys.length := List.length_pos_of_mem mem
    simp only [List.length_cons]
    omega

abbrev Word (Y : Type) := Y → Bool

def splice (cut : Y → Bool) (x y : Word Y) : Word Y :=
  fun i => if cut i then x i else y i

def cross (cut : Y → Bool) (p : Word Y × Word Y) :=
  (splice cut p.1 p.2, splice cut p.2 p.1)

theorem recover (cut : Y → Bool) (p : Word Y × Word Y) :
    cross cut (cross cut p) = p := by
  apply Prod.ext <;> funext i <;> cases h : cut i <;> simp [cross, splice, h]

/-- r lists the accepting rectangle. left and right are duplicate-free
    sublists of words witnessing the two failure patterns. A crossing
    is known to fail the target when the witnesses are taken in order. -/
theorem rectangle_bound (cut : Y → Bool) (target : Word Y → Bool)
    (r left right : List (Word Y))
    (hx : left.Nodup) (hy : right.Nodup)
    (inL : ∀ x ∈ left, x ∈ r) (inR : ∀ y ∈ right, y ∈ r)
    (closed : ∀ x ∈ r, ∀ y ∈ r, splice cut x y ∈ r)
    (fails : ∀ x ∈ left, ∀ y ∈ right, target (splice cut x y) = false) :
    left.length * right.length ≤ (r.filter (fun x => !(target x))).length * r.length := by
  rw [← pair_len, ← pair_len, ← List.length_map (cross cut)]
  apply length_le
  · apply List.Pairwise.map _ _ (pair_nodup hx hy)
    intro a b ne eq
    exact ne (by simpa only [recover] using congrArg (cross cut) eq)
  · intro p hp
    obtain ⟨⟨x,y⟩, mem, rfl⟩ := List.mem_map.mp hp
    obtain ⟨l, r'⟩ := (pair_mem left right x y).mp mem
    have xl := inL x l
    have yr := inR y r'
    exact (pair_mem _ _ _ _).mpr
      ⟨List.mem_filter.mpr ⟨closed x xl y yr, by simp [fails x l y r']⟩, closed y yr x xl⟩

#print axioms recover
#print axioms rectangle_bound
end Errors
