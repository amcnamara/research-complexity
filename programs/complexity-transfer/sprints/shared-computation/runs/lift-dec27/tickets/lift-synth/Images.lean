import Std

/-!
The four binary sign choices distinguish the first two tables. The last
clause records a product, determining its factors only when nonempty.
The arithmetic lemma takes the image count from the hand enumeration.
-/
namespace LiftSynth.Images

variable {I : Type}

def signedZeros (u v : I → Bool) (a b : Bool) (i j : I) : Prop :=
  u i = a ∧ v j = b

theorem recoverSigns {u v u' v' : I → Bool}
    (h : signedZeros u v = signedZeros u' v') : u = u' ∧ v = v' := by
  have hp (i : I) : u' i = u i ∧ v' i = v i := by
    change signedZeros u' v' (u i) (v i) i i
    rw [← h]
    exact ⟨rfl, rfl⟩
  exact ⟨funext fun i => (hp i).1.symm, funext fun i => (hp i).2.symm⟩

def box (a b : I → Prop) (i j : I) : Prop := a i ∧ b j

theorem recoverBox {a b c d : I → Prop} (h : box a b = box c d)
    {i j : I} (ha : a i) (hb : b j) : a = c ∧ b = d := by
  have eq (x y : I) : (a x ∧ b y) ↔ (c x ∧ d y) :=
    Iff.of_eq (congrFun (congrFun h x) y)
  obtain ⟨hc, hd⟩ := (eq i j).mp ⟨ha, hb⟩
  constructor
  · exact funext fun x => propext
      ⟨fun hx => ((eq x j).mp ⟨hx, hb⟩).1, fun hx => ((eq x j).mpr ⟨hx, hd⟩).1⟩
  · exact funext fun y => propext
      ⟨fun hy => ((eq i y).mp ⟨ha, hy⟩).2, fun hy => ((eq i y).mpr ⟨hc, hy⟩).2⟩

private theorem odd_obstruction {d : Nat} (ho : d % 2 = 1) (hd : 1 < d)
    (r : Nat) : ¬ d ∣ 2 ^ r := by
  induction r with
  | zero =>
    intro h
    have := Nat.le_of_dvd (by decide : 0 < 2^0) h
    omega
  | succ r ih =>
    rintro ⟨k, hk⟩
    rw [Nat.pow_succ] at hk
    have hx : d * k % 2 = 0 := by omega
    rw [Nat.mul_mod, ho, Nat.one_mul, Nat.mod_mod] at hx
    obtain ⟨t, ht⟩ := Nat.dvd_of_mod_eq_zero hx
    rw [ht, Nat.mul_comm 2 t, ← Nat.mul_assoc] at hk
    apply ih
    exact ⟨t, by omega⟩

def images (m : Nat) : Nat := 4^m * (1 + (2^m - 1)^2)

/-- The balanced mass of a single negative image cannot have denominator 2^r. -/
theorem noFixedFairSeed {m : Nat} (hm : 2 ≤ m) (r : Nat) :
    ¬ 2 * images m ∣ 2^r := by
  let x := 2^m - 1
  let b := 1 + x^2
  have hx : x % 4 = 3 ∧ 3 ≤ x := by
    have hp : 2^m = 2^(m - 2) * 4 := by
      calc
        2^m = 2^((m-2)+2) := congrArg (fun k => (2:Nat)^k) (by omega)
        _ = _ := Nat.pow_add 2 _ 2
    have hmin := Nat.pow_le_pow_right (by decide : 0 < 2) hm
    unfold x
    omega
  have hb : b % 4 = 2 := by
    unfold b
    rw [Nat.add_mod, Nat.pow_two, Nat.mul_mod, hx.1]
  have hmin : 10 ≤ b := by
    have := Nat.mul_le_mul hx.2 hx.2
    unfold b
    rw [Nat.pow_two]
    omega
  intro h
  apply odd_obstruction (d := b / 2) (by omega) (by omega) r
  have hdiv : b / 2 ∣ b := ⟨2, by omega⟩
  apply Nat.dvd_trans hdiv
  apply Nat.dvd_trans _ h
  change b ∣ 2 * (4^m * b)
  rw [← Nat.mul_assoc, Nat.mul_comm]
  exact Nat.dvd_mul_right b _

example : images 2 = 160 ∧ images 3 = 3200 := by decide

#print axioms recoverSigns
#print axioms recoverBox
#print axioms noFixedFairSeed
end LiftSynth.Images
