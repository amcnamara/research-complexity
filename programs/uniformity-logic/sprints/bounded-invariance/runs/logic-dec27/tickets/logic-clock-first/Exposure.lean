import Std

namespace FirstExposure

abbrev Row := List Bool

/-- Split n-bit strings of a specified parity by their first bit. -/
def rows : Nat → Bool → List Row
  | 0, false => [[]]
  | 0, true => []
  | n+1, b => ((rows n b).map (false :: ·)) ++ ((rows n (!b)).map (true :: ·))

def toggle : Nat → Row → Row
  | _, [] => []
  | 0, b :: xs => (!b) :: xs
  | i+1, b :: xs => b :: toggle i xs

theorem switched {n : Nat} (b : Bool) (i : Nat) (hi : i < n) :
    ((rows n b).map (toggle i)).Perm (rows n (!b)) := by
  induction n generalizing b i with
  | zero => omega
  | succ n ih =>
    cases i with
    | zero =>
      simp only [rows, List.map_append, List.map_map, Function.comp_def,
        toggle, Bool.not_true, Bool.not_false, Bool.not_not]
      exact List.perm_append_comm
    | succ i =>
      have h : i < n := by omega
      have hl := (ih b i h).map (false :: ·)
      have hr := (ih (!b) i h).map (true :: ·)
      simpa only [rows, List.map_append, List.map_map, Function.comp_def, toggle] using
        hl.append hr

variable {α β : Type}

def weight (as : List α) (f : α → Nat) := (as.map f).sum

theorem plus (as : List α) (f g : α → Nat) :
    weight as (fun a => f a + g a) = weight as f + weight as g := by
  induction as with
  | nil => simp [weight]
  | cons a as ih =>
    simp only [weight, List.map_cons, List.sum_cons] at *
    omega

theorem swap (as : List α) (bs : List β) (f : α → β → Nat) :
    weight as (fun a => weight bs (f a)) =
      weight bs (fun b => weight as (fun a => f a b)) := by
  induction as with
  | nil =>
    change 0 = weight bs (fun _ => 0)
    simp [weight, List.map_const', List.sum_replicate_nat]
  | cons a as ih =>
    change weight bs (f a) + weight as (fun a => weight bs (f a)) =
      weight bs (fun b => f a b + weight as (fun x => f x b))
    rw [plus, ih]

theorem bounded (as : List α) {f g : α → Nat}
    (bound : ∀ a, a ∈ as → f a ≤ g a) : weight as f ≤ weight as g := by
  induction as with
  | nil => simp [weight]
  | cons a as ih =>
    have top := bound a (by simp)
    have tail := ih (fun x h => bound x (by simp [h]))
    simp only [weight, List.map_cons, List.sum_cons] at *
    exact Nat.add_le_add top tail

theorem permute {as bs : List α} (p : as.Perm bs) (f : α → Nat) :
    weight as f = weight bs f := by
  induction p with
  | nil => rfl
  | cons _ _ ih =>
    simp only [weight, List.map_cons, List.sum_cons] at *
    rw [ih]
  | swap => simp only [weight, List.map_cons, List.sum_cons]; omega
  | trans _ _ ih₁ ih₂ => exact ih₁.trans ih₂

/-- Fix all free data except the row and the position to change.
    The earliest witnesses chosen from x alone use at most B positions.
    A change forces a read at one endpoint or the other. -/
theorem exposure (n B : Nat) (hn : 0 < n) (read : Row → Nat → Bool)
    (change : Row → Nat → Bool)
    (replay : ∀ x i, i < n → change x i = true →
      read x i = true ∨ read (toggle i x) i = true)
    (cost : ∀ x, weight (List.range n) (fun i => (read x i).toNat) ≤ B) :
    weight (rows n false) (fun x =>
      weight (List.range n) (fun i => (change x i).toNat))
        ≤ 2 * ((rows n false).length * B) := by
  let seen := fun x i => (read x i).toNat
  let hit := fun x i => (change x i).toNat
  let ev := rows n false
  let od := rows n true
  let rs := List.range n
  have eqLen : ev.length = od.length := by
    simpa only [List.length_map, Bool.not_false] using (switched false 0 hn).length_eq
  have side (i : Nat) (hi : i ∈ rs) :
      weight ev (fun x => hit x i) ≤
        weight ev (fun x => seen x i) + weight od (fun x => seen x i) := by
    have perm := switched false i (List.mem_range.mp hi)
    have eq : weight ev (fun x => seen (toggle i x) i) =
        weight od (fun x => seen x i) := by
      simpa only [weight, List.map_map, Function.comp_def] using
        permute perm (fun x => seen x i)
    rw [← eq, ← plus]
    apply bounded
    intro x _
    have hh := replay x i (List.mem_range.mp hi)
    dsimp only [hit, seen]
    cases ha : change x i
    · simp
    · rcases hh ha with h | h <;> simp [h]
  have hs := bounded rs side
  rw [plus, ← swap ev rs hit, ← swap ev rs seen, ← swap od rs seen] at hs
  have both (xs : List Row) :
      weight xs (fun x => weight rs (seen x)) ≤ xs.length * B := by
    have hh := bounded xs (f := fun x => weight rs (seen x))
      (g := fun _ => B) (fun x _ => cost x)
    simpa only [weight, List.map_const', List.sum_replicate_nat] using hh
  have he := both ev
  have ho := both od
  rw [← eqLen] at ho
  change weight ev (fun x => weight rs (hit x)) ≤ 2 * (ev.length * B)
  omega

#print axioms switched
#print axioms exposure
end FirstExposure
