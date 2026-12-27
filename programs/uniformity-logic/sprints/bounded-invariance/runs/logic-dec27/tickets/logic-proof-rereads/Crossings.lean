import Std

/-!
The tokens are the unique start, all cut crossings (arrivals), and the
terminal token. A checked visit takes an arrival to another arrival, or
to the terminal token. A virtual final tick breaks ties at the halt.
-/
namespace CrossingLogs

variable {E C : Type}

def walk (f : E → E) (x : E) : Nat → E
  | 0 => x
  | n+1 => f (walk f x n)

structure Schedule (E : Type) where
  start : E
  halt : E
  next : E → E
  stamp : E → Nat
  fixed : next halt = halt
  prior : ∀ x, x ≠ start → ∃ y, next y = x ∧ stamp y < stamp x

theorem visited (S : Schedule E) (x : E) :
    ∃ t ≤ S.stamp x, walk S.next S.start t = x := by
  induction n : S.stamp x using Nat.strongRecOn generalizing x with
  | ind n ih =>
    by_cases initial : x = S.start
    · exact ⟨0, Nat.zero_le _, initial.symm⟩
    obtain ⟨y, link, lt⟩ := S.prior x initial
    obtain ⟨t, small, seen⟩ := ih (S.stamp y) (by omega) y rfl
    exact ⟨t+1, by omega, by rw [walk, seen, link]⟩

theorem one_run (S : Schedule E) :
    ∃ t ≤ S.stamp S.halt, walk S.next S.start t = S.halt ∧
      ∀ e, ∃ j ≤ t, walk S.next S.start j = e := by
  obtain ⟨t, bound, done⟩ := visited S S.halt
  refine ⟨t, bound, done, fun e => ?_⟩
  obtain ⟨u, _, seen⟩ := visited S e
  by_cases le : u ≤ t
  · exact ⟨u, le, seen⟩
  have persistent : ∀ i, t ≤ i → walk S.next S.start i = S.halt := by
    intro i hi
    induction hi with
    | refl => exact done
    | step _ ih => rw [walk, ih, S.fixed]
  exact ⟨t, Nat.le_refl _, done.trans ((persistent u (by omega)).symm.trans seen)⟩

/-- Each local check certifies a finite sequence of genuine steps with
    the same proof string already fixed, including the parsing state. -/
inductive Path (step : C → C → Prop) : C → C → Prop where
  | nil (x : C) : Path step x x
  | cons {x y z : C} : step x y → Path step y z → Path step x z

theorem chain {step : C → C → Prop} {x y z : C}
    (a : Path step x y) (b : Path step y z) : Path step x z := by
  induction a with
  | nil => exact b
  | cons e _ ih => exact .cons e (ih b)

theorem stitched (S : Schedule E) (config : E → C) (step : C → C → Prop)
    (checked : ∀ e, e ≠ S.halt → Path step (config e) (config (S.next e))) :
    Path step (config S.start) (config S.halt) := by
  have all : ∀ i, Path step (config S.start) (config (walk S.next S.start i)) := by
    intro i
    induction i with
    | zero => exact .nil _
    | succ i ih =>
      rw [walk]
      by_cases endNow : walk S.next S.start i = S.halt
      · rw [endNow, S.fixed]
        rw [endNow] at ih
        exact ih
      · exact chain ih (checked _ endNow)
  obtain ⟨t, _, h, _⟩ := one_run S
  exact h ▸ all t

#print axioms one_run
#print axioms stitched
end CrossingLogs
