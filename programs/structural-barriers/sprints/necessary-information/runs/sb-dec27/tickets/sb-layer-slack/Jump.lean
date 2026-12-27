import ReadOnce
import Graded

/-! Use the wire and input types from sb-width/ReadOnce.lean at
baafb0a7a88536c643a2e229730a9315e2312640. A vertex includes the
physical layer and slot. No gate sees the query rank. -/

namespace Slack
open FullRead Finset
open scoped Classical
noncomputable section

structure Jump (n : ℕ) (V : Type) where
  root : V
  halt : V → Bool
  wire : V → Wire n
  go : V → Bool → V
  out : V → Bool

namespace Jump
variable {n : ℕ} {V : Type} (M : Jump n V)

def run (z : Input n) : ℕ → V
  | 0 => M.root
  | t+1 => M.go (run z t) (z (M.wire (run z t)))

def output (z : Input n) := M.out (M.run z (len n))

/-- The position of each wire in an execution is a proof witness.
No correctness, rank annotation or run cap is assumed. -/
structure Complete where
  pos : Input n → Wire n → ℕ
  all : ∀ z a, pos z a < len n
  order : ∀ z t, t < len n → ∀ a, M.wire (M.run z t) = a ↔ pos z a = t
  halt : ∀ z t, t ≤ len n → (M.halt (M.run z t) = true ↔ t = len n)

variable {M} (C : M.Complete)
namespace Complete

def reset (z : Input n) (t : ℕ) : Input n :=
  fun a => if C.pos z a < t then z a else false

def zeros (M : Jump n V) (v : V) : ℕ → V
  | 0 => v
  | k+1 => M.go (zeros M v k) false

theorem before (z : Input n) (t : ℕ) (ht : t ≤ len n) {u : ℕ} (hu : u ≤ t) :
    M.run (C.reset z t) u = M.run z u := by
  induction u with
  | zero => rfl
  | succ u ih =>
    have h := (C.order z u (by omega) _).mp rfl
    rw [run, ih (by omega), run, reset, if_pos (by omega)]

theorem preserved (z : Input n) (t : ℕ) (ht : t ≤ len n) (a : Wire n) :
    C.pos (C.reset z t) a < t ↔ C.pos z a < t := by
  constructor
  · intro h
    have h₀ := (C.order (C.reset z t) _ (C.all _ a) a).mpr rfl
    rw [C.before z t ht h.le] at h₀
    exact ((C.order z _ (C.all (C.reset z t) a) a).mp h₀).trans_lt h
  intro h
  have h₀ := (C.order z _ (C.all _ a) a).mpr rfl
  rw [← C.before z t ht h.le] at h₀
  exact ((C.order (C.reset z t) _ (C.all z a) a).mp h₀).trans_lt h

theorem after (z : Input n) (t k : ℕ) (ht : t+k ≤ len n) :
    M.run (C.reset z t) (t+k) = zeros M (M.run z t) k := by
  induction k with
  | zero => exact C.before z t ht le_rfl
  | succ k ih =>
    let a := M.wire (M.run (C.reset z t) (t+k))
    have hold := (C.order (C.reset z t) (t+k) (by omega) a).mp rfl
    have hf : C.reset z t a = false :=
      if_neg (fun h => by have := (C.preserved z t (by omega) a).mpr h; omega)
    unfold a at hf
    rw [Nat.add_succ, run, hf, ih (by omega), zeros]

include C in
theorem rank_le {z y : Input n} {s t : ℕ} (hs : s ≤ len n) (_ht : t ≤ len n)
    (meet : M.run z s = M.run y t) : s ≤ t := by
  by_contra! gt
  let k := len n - s
  have ha : s+k = len n := by unfold k; omega
  have hb : t+k < len n := by omega
  have done := (C.halt (C.reset z s) (s+k) ha.le).mpr ha
  rw [C.after z s k ha.le, meet, ← C.after y t k hb.le] at done
  exact hb.ne ((C.halt _ _ hb.le).mp done)

theorem unseen (z : Input n) (t : ℕ) (ht : t ≤ len n) (a : Wire n) :
    t ≤ C.pos z a ↔ ∃ k, t+k < len n ∧ M.wire (zeros M (M.run z t) k) = a := by
  have same := C.preserved z t ht a
  constructor
  · intro hp
    let k := C.pos (C.reset z t) a - t
    have eq : C.pos (C.reset z t) a = t+k := by unfold k; omega
    have hk : t+k < len n := eq.symm.trans_lt (C.all _ _)
    exact ⟨k, hk, by rw [← C.after z t k hk.le]; exact (C.order _ _ hk a).mpr eq⟩
  rintro ⟨k, hk, he⟩
  rw [← C.after z t k hk.le] at he
  have := (C.order _ _ hk a).mp he
  omega

/-- Every physical merge preserves the query count and the exact read set. -/
theorem merge {z y : Input n} {s t : ℕ} (hs : s ≤ len n) (ht : t ≤ len n)
    (meet : M.run z s = M.run y t) :
    s = t ∧ ∀ a, C.pos z a < s ↔ C.pos y a < t := by
  have eq := Nat.le_antisymm (C.rank_le hs ht meet) (C.rank_le ht hs meet.symm)
  subst t
  refine ⟨rfl, fun a => ?_⟩
  rw [← not_le, ← not_le, C.unseen z s hs a, C.unseen y s hs a, meet]

#print axioms merge
end Complete
end Jump
end
end Slack
