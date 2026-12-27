/- Reindex the large coordinate at a cut before charging the memory states.
   Count seed pairs as a list with multiplicity. All rewards are integer units. -/
import Std
namespace UniformCut

variable {X Y L R M : Type}

def total (xs : List X) (f : X → Nat) := (xs.map f).sum

private theorem distribute (xs : List X) (f g : X → Nat) :
    total xs (fun x => f x + g x) = total xs f + total xs g := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    simp only [total, List.map_cons, List.sum_cons] at *
    omega

theorem transpose (xs : List X) (ys : List Y) (f : X → Y → Nat) :
    total xs (fun x => total ys (f x)) = total ys (fun y => total xs (fun x => f x y)) := by
  induction xs with
  | nil =>
    induction ys <;> simp [total] at * <;> assumption
  | cons x xs ih =>
    simp only [show ∀ (g : X → Nat), total (x::xs) g = g x + total xs g from
        fun g => by simp [total]]
    rw [distribute, ih]

private theorem add_error (xs : List X) (f g : X → Nat) (e : Nat)
    (h : ∀ x, f x ≤ g x + e) :
    total xs f ≤ total xs g + xs.length * e := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    have t := h x
    simp only [total, List.length_cons, List.map_cons, List.sum_cons, Nat.add_mul,
      Nat.one_mul] at *
    omega

private theorem permutes (xs : List X) (p : X → X) (g : X → Nat)
    (h : (xs.map p).Perm xs) : total xs (fun x => g (p x)) = total xs g := by
  have aux (a b : List X) (ab : a.Perm b) : total a g = total b g := by
    induction ab <;> simp [total] at * <;> omega
  simpa [total, Function.comp_def] using aux _ _ h

def joint (xs : List X) (pairs : List (L × R)) (move : L → X → X)
    (memory : X → L → M) (pay : X → M → R → Nat) :=
  total pairs (fun p => total xs (fun x => pay (move p.1 x) (memory x p.1) p.2))

theorem condition (xs : List X) (pairs : List (L × R))
    (move back : L → X → X) (memory : X → L → M) (pay : X → M → R → Nat)
    (p : ∀ v, (xs.map (move v)).Perm xs) (inv : ∀ v x, back v (move v x) = x) :
    joint xs pairs move memory pay =
      total xs (fun z => total pairs (fun a => pay z (memory (back a.1 z) a.1) a.2)) := by
  unfold joint
  -- Reindex separately for each seed pair, using the uniform starting point.
  rw [transpose xs pairs (fun z a => pay z (memory (back a.1 z) a.1) a.2)]
  apply congrArg (total pairs)
  funext a
  simpa only [inv] using permutes xs (move a.1)
    (fun z => pay z (memory (back a.1 z) a.1) a.2) (p a.1)

variable [DecidableEq M]

private theorem unique (ms : List M) (m : M) (a : Nat) (once : ms.Nodup) :
    total ms (fun i => if m = i then a else 0) = if m ∈ ms then a else 0 := by
  induction ms with
  | nil => simp [total]
  | cons i ms ih =>
    obtain ⟨hn, hd⟩ := List.nodup_cons.mp once
    have e := ih hd
    simp only [total, List.map_cons, List.sum_cons, List.mem_cons] at *
    by_cases eq : m = i
    · subst m
      simp [e, hn]
    · simp [e, eq]

private theorem expand (pairs : List (L × R)) (ms : List M)
    (once : ms.Nodup) (all : ∀ i, i ∈ ms) (mem : L → M) (pay : M → R → Nat) :
    total pairs (fun a => pay (mem a.1) a.2) =
    total ms (fun i => total pairs (fun a => if mem a.1 = i then pay i a.2 else 0)) := by
  rw [transpose ms pairs (fun i a => if mem a.1 = i then pay i a.2 else 0)]
  apply congrArg (total pairs)
  funext a
  have replace : (fun i => if mem a.1 = i then pay i a.2 else 0) =
      (fun i => if mem a.1 = i then pay (mem a.1) a.2 else 0) := by
    funext i
    split <;> simp_all
  rw [replace, unique _ _ _ once, if_pos (all _)]

/-- One side of the error estimate. Swap the two lists to get the reverse side.
    The seed-pair laws are expressed in common units. For uniform points the
    factor xs.length cancels exactly on normalization. -/
theorem cut (xs : List X) (a b : List (L × R)) (ms : List M)
    (once : ms.Nodup) (all : ∀ i, i ∈ ms)
    (move back : L → X → X) (memory : X → L → M) (pay : X → M → R → Nat)
    (p : ∀ v, (xs.map (move v)).Perm xs) (inv : ∀ v x, back v (move v x) = x)
    (K E : Nat) (bound : ∀ z i w, pay z i w ≤ K)
    (mix : ∀ (left : L → Bool) (right : R → Nat), (∀ w, right w ≤ K) →
      total a (fun t => if left t.1 then right t.2 else 0) ≤
      total b (fun t => if left t.1 then right t.2 else 0) + E) :
    joint xs a move memory pay ≤ joint xs b move memory pay + xs.length * (ms.length*E) := by
  rw [condition xs a move back memory pay p inv, condition xs b move back memory pay p inv]
  apply add_error
  intro z
  let mem := fun v => memory (back v z) v
  rw [expand a ms once all mem (pay z), expand b ms once all mem (pay z)]
  apply add_error
  intro i
  simpa only [decide_eq_true_eq] using
    mix (fun v => decide (mem v = i)) (pay z i) (bound z i)

#print axioms condition
#print axioms cut
end UniformCut
