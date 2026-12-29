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
-- Fresh positions can now be taken for a variable number of required hits.
-- The second phase uses artificial positions to keep this requirement positive.
inductive Fresh (q cap : Nat) : List Nat → List W → Prop where
  | stop {ws} (bound : ws.length ≤ cap) : Fresh q cap [] ws
  | branch {t ts ws} (units : List C) (mass : units.length ≤ q)
      (guard : ∀ w ∈ ws, t ≤ (units.filter (hit w)).length)
      (next : ∀ c ∈ units, Fresh q cap ts (ws.filter (fun w => hit w c))) :
      Fresh q cap (t :: ts) ws

def weight : List Nat → Nat
  | [] => 1
  | t :: ts => t * weight ts

theorem weighted {q cap : Nat} {ts : List Nat} {ws : List W}
    (cert : Fresh hit q cap ts ws) :
    ws.length * weight ts ≤ q ^ ts.length * cap := by
  induction cert with
  | stop h => simpa [weight] using h
  | @branch t ts ws units mass guard _ ih =>
    have scale (cs : List C) (sub : ∀ c ∈ cs, c ∈ units) :
        total hit ws cs * weight ts ≤ cs.length * (q ^ ts.length * cap) := by
      induction cs with
      | nil => simp [total]
      | cons c cs hyp =>
        rw [total, Nat.add_mul, List.length_cons, Nat.succ_mul, Nat.add_comm _ (q ^ ts.length * cap)]
        exact Nat.add_le_add (ih c (sub c (by simp))) (hyp (fun v hv => sub v (by simp [hv])))
    rw [weight, ← Nat.mul_assoc, List.length_cons, Nat.pow_succ, Nat.mul_comm _ q, Nat.mul_assoc q (q ^ ts.length) cap]
    exact Nat.le_trans (Nat.mul_le_mul_right _ (lower hit ws units t guard))
      (Nat.le_trans (scale units fun _ h => h) (Nat.mul_le_mul_right _ mass))

-- Of q units, at most a sit at artificial positions.
theorem prescribed {q h a artificial real blocked : Nat}
    (eq : q = artificial + real) (pad : artificial ≤ a)
    (miss : real - blocked < q - h) : h + 1 - a ≤ blocked := by
  omega

theorem two_phases {q cap h : Nat} {ws : List W}
    (cert : Fresh hit q cap (List.replicate (h+1) (h+1) ++ (List.range h).reverse.map Nat.succ) ws) :
    ws.length * ((h+1)^(h+1) * weight ((List.range h).reverse.map Nat.succ)) ≤ q^(2*h+1)*cap := by
  have app (xs ys : List Nat) : weight (xs ++ ys) = weight xs * weight ys := by
    induction xs with
    | nil => simp [weight]
    | cons x xs ih => simp [weight, ih, Nat.mul_assoc]
  have rep (i t : Nat) : weight (List.replicate i t) = t^i := by
    induction i with
    | zero => simp [weight]
    | succ i ih => rw [List.replicate_succ, weight, ih, Nat.pow_succ, Nat.mul_comm]
  have hstep := weighted hit cert
  rw [app, rep, List.length_append, List.length_replicate, List.length_map, List.length_reverse, List.length_range,
      show h + 1 + h = 2*h + 1 by omega] at hstep
  exact hstep

#print axioms prescribed
#print axioms weighted
#print axioms two_phases
end Surplus
