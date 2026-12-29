import Std

/-! A finite positive trajectory cannot run far into the two-input
    disjunction gated by a delayed negative self input. Time is padded
    on the left by at least D zero bits. -/
namespace FourResidues

variable {x : Nat → Bool} {s a b D L : Nat}

def Rule (x : Nat → Bool) (a b s L : Nat) :=
  ∀ t, t ≤ L → x t = ((x (t+a) || x (t+b)) && !x (t+s))

def First (x : Nat → Bool) (s t : Nat) :=
  x t = true ∧ ∀ z, z < t → z % s = t % s → x z = false

theorem gap {z t : Nat} (lt : z < t) (eq : z % s = t % s) : z+s ≤ t := by
  have hz := Nat.mod_add_div z s
  have ht := Nat.mod_add_div t s
  have h : z / s < t / s := by
    apply Nat.lt_of_not_ge
    intro le
    have := Nat.mul_le_mul_left s le
    omega
  have h' := Nat.mul_le_mul_left s (show z/s + 1 ≤ t/s from h)
  rw [Nat.mul_add, Nat.mul_one] at h'
  omega

theorem next_first (rule : Rule x a b s L)
    (pad : ∀ z, x z = true → D ≤ z)
    {t : Nat} (first : First x s t) {d : Nat} (hd : d ≤ D) (step : d = a ∨ d = b)
    (ht : t+d ≤ L) (onBit : x (t+d) = true) : First x s (t+d) := by
  refine ⟨onBit, ?_⟩
  intro z earlier eq
  cases hz : x z with
  | false => rfl
  | true =>
    have lo := pad z hz
    have space := gap earlier eq
    have strict : z+s < t+d := by
      apply Nat.lt_of_le_of_ne space
      intro close
      have bad := rule z (by omega)
      rw [close, onBit, hz] at bad
      simp at bad
    let k := z-d
    have add : k+d = z := by unfold k; omega
    have same : k % s = t % s := by
      have he : (k+d) % s = (t+d) % s := by rwa [add]
      have h1 := Nat.mod_add_div (k+d) s
      have h2 := Nat.mod_add_div (t+d) s
      have p : k + s*((t+d)/s) = t + s*((k+d)/s) := by omega
      have := congrArg (fun n => n % s) p
      simpa using this
    have f0 := first.2 k (by omega) same
    have f1 := first.2 (k+s) (by omega) (by rw [Nat.add_mod_right, same])
    have bad := rule k (by omega)
    have pos : x (k+d) = true := by rwa [add]
    rcases step with rfl | rfl <;> simp [f0, f1, pos] at bad

theorem chain (rule : Rule x a b s L)
    (pad : ∀ z, x z = true → D ≤ z)
    (ha : 0 < a) (hb : 0 < b) (da : a ≤ D) (db : b ≤ D)
    (l : List Nat) {t : Nat} (first : First x s t)
    (can : ∀ z, t ≤ z → First x s z → z % s ∈ l)
    (room : t + l.length * D ≤ L) : False := by
  induction n : l.length generalizing l t with
  | zero =>
    have := can t (by omega) first
    simp [List.eq_nil_of_length_eq_zero n] at this
  | succ k ih =>
    have hm := can t (by omega) first
    have hn : (l.erase (t % s)).length = k := by
      rw [List.length_erase_of_mem hm, n]; rfl
    rw [n, Nat.succ_mul] at room
    have someStep : ∃ d, (d = a ∨ d = b) ∧ x (t+d) = true := by
      have h := rule t (by omega)
      rw [first.1] at h
      by_cases act : x (t+a) = true
      · exact ⟨a,Or.inl rfl,act⟩
      refine ⟨b,Or.inr rfl,?_⟩
      simp [act] at h
      exact h.1
    obtain ⟨d,step,onBit⟩ := someStep
    have pd : 0 < d := by omega
    have hd : d ≤ D := by omega
    have nf := next_first rule pad first hd step (by omega) onBit
    have can' : ∀ z, t+d ≤ z → First x s z → z % s ∈ l.erase (t % s) := by
      intro z later fz
      have diff : z % s ≠ t % s := by
        intro eq
        have bad := fz.2 t (by omega) eq.symm
        rw [first.1] at bad
        contradiction
      exact (List.mem_erase_of_ne diff).mpr (can z (by omega) fz)
    exact ih _ nf can' (by rw [hn]; omega) hn

theorem short (rule : Rule x a b s L)
    (pad : ∀ z, x z = true → D ≤ z)
    (ha : 0 < a) (hb : 0 < b) (hs : 0 < s) (da : a ≤ D) (db : b ≤ D)
    {t : Nat} (first : First x s t) : L < t + s*D := by
  apply Nat.lt_of_not_ge
  intro h
  exact chain rule pad ha hb da db (List.range s) first
    (fun z _ _ => List.mem_range.mpr (Nat.mod_lt z hs)) (by simpa)

#print axioms short
end FourResidues
