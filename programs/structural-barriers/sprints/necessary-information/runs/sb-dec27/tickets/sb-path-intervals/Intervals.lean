import Blocks
import FixedTable

/-!
The cap is on each real input. A table interval begins at zero if
the initial read is a table cell, or immediately after an address
read. A final address also ends a block but costs no table start.
-/

namespace FullRead.Machine
open Adaptive.Plan

variable {n : ℕ} {S : Type} (M : Machine n S)

def address (z : Input n) (t : ℕ) : Bool :=
  (t < len n) && (M.wire t (M.run z t)).isLeft

def changes (z : Input n) : ℕ → ℕ
  | 0 => 0
  | t+1 => changes z t + if M.address z t ∧ ¬ M.address z (t+1) then 1 else 0

def intervals (z : Input n) :=
  (if M.address z 0 then 0 else 1) + M.changes z (len n - 1)

def Capped (k : ℕ) : Prop := ∀ z, M.intervals z ≤ k

theorem final_charge (k : ℕ) (cap : M.Capped k) (z : Input n) :
    M.changes z (len n) ≤ k+1 := by
  have h := cap z
  unfold intervals at h
  have lenpos : 0 < len n := by unfold len; have := Nat.two_pow_pos n; omega
  calc
    _ = M.changes z (len n - 1 + 1) := by rw [Nat.sub_add_cancel lenpos]
    _ ≤ k+1 := by rw [changes]; split <;> omega

theorem changes_replay {z y : Input n} {t : ℕ}
    (same : ∀ w ∈ M.past z t, y w = z w) :
    M.changes y t = M.changes z t ∧ M.address y t = M.address z t := by
  have state : M.address y t = M.address z t := by
    simp only [address,(M.replay same).1]
  refine ⟨?_,state⟩
  clear state
  induction t with
  | zero => rfl
  | succ t ih =>
    have pre : ∀ w ∈ M.past z t, y w = z w :=
      fun w hw => same w (M.mono z (Nat.le_succ t) hw)
    rw [changes,changes,ih pre]
    simp only [address,(M.replay pre).1,(M.replay same).1]

theorem fixed_mark (V : Table n) (z : Input n) (t u : ℕ) (time : t+u = len n) :
    (M.fixed V).marked (u,M.run z t) = M.address z t := by
  have clock : len n - u = t := by omega
  have pos : 0 < u ↔ t < len n := by omega
  simp only [marked,fixed,address,clock,pos]
  cases M.wire t (M.run z t) <;> rfl

/-- Forcing a single reply changes no earlier start, even at a
boundary between a table step and the next address. -/
theorem charge_edge (V : Table n) (fresh : M.Fresh) (z : Input n) (u t : ℕ)
    (time : t+(u+1) = len n) (b : Bool) :
    ∃ y, M.run y (t+1) = (M.fixed V).edge (u+1) (M.run z t) b ∧
      M.changes y (t+1) = M.changes z t + (M.fixed V).endsBlock u (M.run z t)
        ((M.fixed V).edge (u+1) (M.run z t) b) := by
  let w := M.wire t (M.run z t)
  let bit := Sum.elim (fun _ => b) V w
  let y := Function.update z w bit
  have new : w ∉ M.past z t := fresh z t (by omega)
  have same : ∀ v ∈ M.past z t, y v = z v := by
    intro v hv
    exact Function.update_of_ne (by rintro rfl; exact new hv) _ _
  have step : M.run y (t+1) = (M.fixed V).edge (u+1) (M.run z t) b := by
    have clock : len n - (u+1) = t := by omega
    rw [run,(M.replay same).1]
    change M.move t (M.run z t) (y w) = _
    rw [show y w = bit by simp [y]]
    simp only [edge,fixed,clock,bit,w]
    cases M.wire t (M.run z t) <;> rfl
  obtain ⟨pastEq,current⟩ := M.changes_replay same
  refine ⟨y,step,?_⟩
  rw [changes,pastEq,current,endsBlock,← step,
    M.fixed_mark V z t (u+1) time,M.fixed_mark V y (t+1) u (by omega)]

theorem remaining_blocks (V : Table n) (fresh : M.Fresh) {k : ℕ} (cap : M.Capped k)
    (u t : ℕ) (z : Input n) (time : t+u = len n) :
    (M.fixed V).blocks u (M.run z t) + M.changes z t ≤ k+1 := by
  induction u generalizing t z with
  | zero =>
    simp at time
    simpa [blocks,time] using M.final_charge k cap z
  | succ u ih =>
    have branch (b : Bool) :
        (M.fixed V).endsBlock u (M.run z t) ((M.fixed V).edge (u+1) (M.run z t) b)
        + (M.fixed V).blocks u ((M.fixed V).edge (u+1) (M.run z t) b)
        + M.changes z t ≤ k+1 := by
      obtain ⟨y,step,chg⟩ := M.charge_edge V fresh z u t time b
      have h := ih (t+1) y (by omega)
      rw [step,chg] at h
      omega
    rw [blocks]
    have l := branch false
    have r := branch true
    dsimp only
    omega

theorem blocks_bound (V : Table n) (fresh : M.Fresh) {k : ℕ} (cap : M.Capped k) :
    (M.fixed V).blocks (len n) M.initial ≤ k+1 := by
  simpa [run,changes] using M.remaining_blocks V fresh cap (len n) 0
    (diag (fun _ => false) V) (by simp)

#print axioms blocks_bound
end FullRead.Machine
