import Std

/- Active centers have a fixed order with unused future slots padded by none.
   Each direction records at most one answer per center. -/
namespace ErasureStar
abbrev Record := List (Option Bool)

def factor (entry : Option Bool) (b : Bool) : Nat :=
  match entry with
  | none => 1
  | some c => if c = b then 2 else 0

def weight : Record → List Bool → Nat
  | [], _ => 1
  | _ :: _, [] => 0
  | c :: tail, b :: w => factor c b * weight tail w

/-- At a fresh slot the two outcomes give exactly a doubling and a zero.
    In particular the mean is unchanged even for history-dependent choices. -/
theorem step (pre post : Record) (w : List Bool) :
    let x := weight (pre ++ none :: post) w
    let y := weight (pre ++ some false :: post) w
    let z := weight (pre ++ some true :: post) w
    (y = 2*x ∧ z = 0) ∨ (z = 2*x ∧ y = 0) := by
  induction pre generalizing w with
  | nil =>
    cases w with
    | nil => simp [weight]
    | cons b w => cases b <;> simp [weight, factor]
  | cons a tail ih =>
    cases w with
    | nil => simp [weight]
    | cons b w =>
      rcases ih w with ⟨hy,hz⟩ | ⟨hz,hy⟩
      · left
        simp only [List.cons_append, weight, hy, hz, Nat.mul_zero, and_true]
        rw [Nat.mul_left_comm]
      · right
        simp only [List.cons_append, weight, hy, hz, Nat.mul_zero, and_true]
        rw [Nat.mul_left_comm]

def total : Nat → (List Bool → Nat) → Nat
  | 0, f => f []
  | n+1, f => total n (fun w => f (false :: w)) + total n (fun w => f (true :: w))

theorem linear (n a : Nat) (f g : List Bool → Nat) :
    total n (fun w => a * f w + g w) = a * total n f + total n g := by
  induction n generalizing f g with
  | zero => rfl
  | succ k ih =>
    simp only [total, ih, Nat.mul_add]
    omega

theorem zeroTotal (n : Nat) : total n (fun _ => 0) = 0 := by
  induction n <;> simp_all [total]

theorem scale (n a : Nat) (f : List Bool → Nat) :
    total n (fun w => a * f w) = a * total n f := by
  simpa [zeroTotal] using linear n a f (fun _ => 0)

theorem normalize (r : Record) : total r.length (weight r) = 2 ^ r.length := by
  induction r with
  | nil => rfl
  | cons x r ih =>
    simp only [List.length_cons, total, weight, scale, ih, Nat.pow_succ]
    cases x with
    | none => simp [factor, Nat.mul_two]
    | some v => cases v <;> simp [factor, Nat.mul_comm]

def mass : List Record → List Bool → Nat
  | [], _ => 0
  | r :: rest, w => weight r w + mass rest w

theorem massTotal (rs : List Record) (n : Nat) (len : ∀ r ∈ rs, r.length = n) :
    total n (mass rs) = rs.length * 2 ^ n := by
  induction rs with
  | nil => simp [mass, zeroTotal]
  | cons r rs ih =>
    have h : total n (weight r) = 2 ^ n := by
      rw [← len r (by simp)]
      exact normalize r
    have ht := ih (fun x hx => len x (by simp [hx]))
    have lin := linear n 1 (weight r) (mass rs)
    rw [h, ht] at lin
    rw [List.length_cons, Nat.succ_mul, Nat.add_comm]
    simpa only [Nat.one_mul] using lin

theorem witness (n budget : Nat) (f : List Bool → Nat) (h : total n f ≤ budget * 2^n) :
    ∃ w, w.length = n ∧ f w ≤ budget := by
  induction n generalizing f with
  | zero => exact ⟨[],rfl,by simpa [total] using h⟩
  | succ n ih =>
    simp only [total, Nat.pow_succ, ← Nat.mul_assoc] at h
    by_cases a : total n (fun w => f (false :: w)) ≤ budget * 2^n
    · obtain ⟨w,hw,hf⟩ := ih _ a
      exact ⟨false :: w, by simp [hw], hf⟩
    · have b : total n (fun w => f (true :: w)) ≤ budget * 2^n := by omega
      obtain ⟨w,hw,hf⟩ := ih _ b
      exact ⟨true :: w, by simp [hw], hf⟩

def hits (rs : List Record) (w : List Bool) : List Record :=
  rs.filter (fun r => 0 < weight r w)

theorem massBound (rs : List Record) (w : List Bool) (b : Nat)
    (bound : ∀ r ∈ rs, weight r w ≤ b) :
    mass rs w ≤ (hits rs w).length * b := by
  induction rs with
  | nil => simp [mass, hits]
  | cons r rest ih =>
    have h := bound r (by simp)
    have ht := ih (fun x hx => bound x (by simp [hx]))
    unfold hits at *
    by_cases test : 0 < weight r w
    · simp [mass, test, Nat.succ_mul]
      omega
    · have zero : weight r w = 0 := by omega
      simpa [mass, zero] using ht

/-- A single target works for both colors after the long signatures have
    been discarded. The lower bounds supplied here are for truncated weights. -/
theorem bothColors (l r dropped : List Record) (n b m : Nat)
    (len : ∀ x ∈ dropped, x.length = n)
    (large : ∀ w : List Bool, w.length = n →
      m + dropped.length ≤ mass l w + mass dropped w ∧
      m + dropped.length ≤ mass r w + mass dropped w)
    (bound : ∀ w, ∀ x ∈ l ++ r, weight x w ≤ b) :
    ∃ w : List Bool, w.length = n ∧ m ≤ (hits l w).length * b ∧
       m ≤ (hits r w).length * b := by
  obtain ⟨w,hw,hd⟩ := witness n dropped.length (mass dropped) (Nat.le_of_eq (massTotal dropped n len))
  obtain ⟨hl,hr⟩ := large w hw
  have al := massBound l w b (fun x hx => bound w x (by simp [hx]))
  have ar := massBound r w b (fun x hx => bound w x (by simp [hx]))
  exact ⟨w,hw,by omega,by omega⟩

/-- Two positive records agree at any slot filled by both. -/
theorem agree (r s : Record) (w : List Bool) (i : Nat)
    (a b : Bool) (hr : 0 < weight r w) (hs : 0 < weight s w)
    (ra : r[i]? = some (some a)) (sb : s[i]? = some (some b)) : a = b := by
  induction i generalizing r s w with
  | zero =>
    cases r <;> cases s <;> simp_all only [List.getElem?_nil, List.getElem?_cons_zero,
      reduceCtorEq, Option.some.injEq]
    cases w with
    | nil => simp [weight] at hr
    | cons c tail =>
      simp [weight, factor] at hr hs
      by_cases h : a = c
      · by_cases e : b = c
        · exact h.trans e.symm
        · simp [e] at hs
      · simp [h] at hr
  | succ i ih =>
    cases r <;> cases s <;> simp_all only [List.getElem?_nil, List.getElem?_cons_succ,
      reduceCtorEq]
    cases w with
    | nil => simp [weight] at hr
    | cons c tail =>
      simp only [weight] at hr hs
      exact ih _ _ tail (Nat.pos_of_mul_pos_left hr) (Nat.pos_of_mul_pos_left hs) ra sb

#print axioms step
#print axioms normalize
#print axioms bothColors
#print axioms agree
end ErasureStar
