import Std

namespace Surplus

variable {W C : Type} (hit : W → C → Bool)

-- A unit in cs names a coordinate and digit. Repetition records weight.
def total (ws : List W) : List C → Nat
  | [] => 0
  | c :: cs => (ws.filter (fun w => hit w c)).length + total ws cs

theorem add_word (w : W) (ws : List W) (cs : List C) :
    total hit (w :: ws) cs = total hit ws cs + (cs.filter (hit w)).length := by
  induction cs with
  | nil => simp [total]
  | cons c cs ih =>
    simp only [total, ih, List.filter_cons]
    cases h : hit w c <;> simp [h] <;> omega

theorem lower (ws : List W) (cs : List C) (t : Nat)
    (ok : ∀ w ∈ ws, t ≤ (cs.filter (hit w)).length) :
    ws.length*t ≤ total hit ws cs := by
  induction ws with
  | nil =>
    simp only [List.length_nil, Nat.zero_mul]
    exact Nat.zero_le _
  | cons w ws ih =>
    specialize ih fun v hv => ok v (List.mem_cons_of_mem _ hv)
    rw [List.length_cons, Nat.succ_mul, add_word]
    exact Nat.add_le_add ih (ok w (List.mem_cons_self ..))

theorem upper (ws : List W) (cs : List C) (r : Nat)
    (ok : ∀ c ∈ cs, (ws.filter (fun w => hit w c)).length ≤ r) :
    total hit ws cs ≤ cs.length*r := by
  induction cs with
  | nil => simp [total]
  | cons c cs ih =>
    specialize ih fun v hv => ok v (List.mem_cons_of_mem _ hv)
    rw [total, List.length_cons, Nat.succ_mul, Nat.add_comm _ r]
    exact Nat.add_le_add (ok c (List.mem_cons_self ..)) ih

-- Fresh-coordinate choices and Hall's exception bound supply a certificate.
inductive Certificate (q t err cap : Nat) : Nat → List W → Prop where
  | stop {ws} (bound : ws.length ≤ cap) : Certificate q t err cap 0 ws
  | branch {i ws} (good : List W) (units : List C) (mass : units.length = q)
      (remove : ws.length ≤ good.length+err)
      (guard : ∀ w ∈ good, t ≤ (units.filter (hit w)).length)
      (next : ∀ c ∈ units, Certificate q t err cap i (good.filter (fun w => hit w c))) :
      Certificate q t err cap (i+1) ws

def bound (q t err cap : Nat) : Nat → Nat
  | 0 => cap
  | i+1 => (q * bound q t err cap i)/t + err

theorem iterate {q t err cap i : Nat} {ws : List W} (pos : 0 < t)
    (cert : Certificate hit q t err cap i ws) : ws.length ≤ bound q t err cap i := by
  induction cert with
  | stop h => exact h
  | @branch i ws good units mass remove guard _ ih =>
    have h := Nat.le_trans (lower hit good units t guard)
      (upper hit good units (bound q t err cap i) ih)
    rw [mass] at h
    exact Nat.le_trans remove (Nat.add_le_add_right ((Nat.le_div_iff_mul_le pos).2 h) _)

#print axioms add_word
#print axioms iterate
end Surplus
