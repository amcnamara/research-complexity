import Isolation

/-! The two unary length fields give three possible rounding boundaries.
No test of a simulated machine, or of its row table, is needed here. -/
namespace Deadline

/-- L is the common width, x is one plus a framed index. Leading zero
padding has length off. The two payloads have lengths e and m. A is one
plus the index with every bit after the machine frame replaced by one. -/
structure Frame (L x : ℕ) where
  off : ℕ
  e : ℕ
  m : ℕ
  a : ℕ
  A : ℕ
  len : L = off + 2*e + 2 + 2*m + 1 + a
  pos : 0 < x
  topLo : A + 2^(e + 2*m + 1 + a) ≤ 2^(L-off)
  topHi : 2^(L-off) < x + 2^(e + 2*m + 1 + a + 1)
  innerLo : x + 2^(m+a) ≤ A
  innerHi : A < x + 2^(m+a+1)
  frameGrid : 2^(2*m+1+a) ∣ A
  deadlineGrid : 2^a ∣ x

variable {L x H t G : ℕ}

/-- Construct the bounds from the numerical values of the two payloads.
The two equalities are just the base-two concatenation equations. -/
def fromDigits {o e m a E M A : ℕ} (len : L = o + 2*e + 2 + 2*m + 1 + a)
    (pos : 0 < x) (he : E < 2^e) (hm : M < 2^m)
    (first : A + (2^(e+1) - 1 - E) * 2^(2*m+1+a) = 2^(L-o))
    (next : x + (2^(m+1) - 1 - M) * 2^a = A) : Frame L x := by
  have bounds (i b j : ℕ) (hb : b < 2^i) :
      2^(i+j) ≤ (2^(i+1)-1-b)*2^j ∧ (2^(i+1)-1-b)*2^j + 2^j ≤ 2^(i+j+1) := by
    rw [pow_add, pow_succ, pow_succ, ← Nat.succ_mul]
    constructor
    · exact Nat.mul_le_mul_right _ (by omega)
    · rw [pow_add, mul_right_comm]
      exact Nat.mul_le_mul_right _ (by omega)
  have f := bounds e E (2*m+1+a) he
  rw [show e+(2*m+1+a) = e+2*m+1+a by omega] at f
  have g := bounds m M a hm
  have lt : (2^(m+1)-1-M)*2^a < 2^(2*m+1+a) := by
    have h := Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : m+a+1 ≤ 2*m+1+a)
    have := Nat.two_pow_pos a
    omega
  have fg : 2^(2*m+1+a) ∣ A := by
    have h := Nat.pow_dvd_pow 2 (by omega : 2*m+1+a ≤ L-o)
    rw [← first] at h
    exact (Nat.dvd_add_iff_left (dvd_mul_left _ _)).mpr h
  have dg : 2^a ∣ x := by
    have h := dvd_trans (Nat.pow_dvd_pow 2 (by omega : a ≤ 2*m+1+a)) fg
    rw [← next] at h
    exact (Nat.dvd_add_iff_left (dvd_mul_left _ _)).mpr h
  have := Nat.two_pow_pos a
  exact ⟨o,e,m,a,A,len,pos,by omega,by omega,by omega,by omega,fg,dg⟩

private lemma Frame.bounds (f : Frame L x) : x < f.A ∧ f.A < 2^(L-f.off) := by
  have := f.innerLo
  have := f.topLo
  have := Nat.two_pow_pos (f.m+f.a)
  have := Nat.two_pow_pos (f.e+2*f.m+1+f.a)
  omega

private lemma noTop (h : Frame L H) (ho : h.off = 0) (f : Frame L x) :
    2^(L-f.off) ≠ H ∧ f.A ≠ H := by
  have hh := h.bounds
  have hhi := h.topHi
  rw [ho, Nat.sub_zero] at hh hhi
  have top := f.bounds
  have hl := h.len
  have fl := f.len
  by_cases fo : f.off = 0
  · rw [fo, Nat.sub_zero] at top ⊢
    refine ⟨by omega, ?_⟩
    intro heq
    have lo := f.topLo
    have hi := f.topHi
    rw [fo, Nat.sub_zero] at lo hi
    have hard := h.topLo
    rw [ho, Nat.sub_zero] at hard
    have same : f.e = h.e := by
      rcases lt_trichotomy f.e h.e with a | a | a
      · have := Nat.pow_le_pow_right (by decide : 0 < 2)
          (by omega : h.e+2*h.m+1+h.a+1 ≤ f.e+2*f.m+1+f.a)
        omega
      · exact a
      · have := Nat.pow_le_pow_right (by decide : 0 < 2)
          (by omega : f.e+2*f.m+1+f.a+1 ≤ h.e+2*h.m+1+h.a)
        omega
    have fg := f.frameGrid
    rw [heq, show 2*f.m+1+f.a = 2*h.m+1+h.a by omega] at fg
    have lower := Nat.le_of_dvd (by omega : 0 < h.A-H) (Nat.dvd_sub h.frameGrid fg)
    have upper := Nat.pow_le_pow_right (by decide : 0 < 2)
      (by omega : h.m+h.a+1 ≤ 2*h.m+1+h.a)
    have := h.innerHi
    omega
  · have a := Nat.pow_le_pow_right (by decide : 0 < 2)
      (by omega : L-f.off ≤ L-1)
    have b := Nat.pow_le_pow_right (by decide : 0 < 2)
      (by omega : h.e+2*h.m+1+h.a+1 ≤ L-1)
    have c : 2^L = 2^(L-1)*2 := by
      conv => lhs; rw [← Nat.sub_add_cancel (by omega : 1 ≤ L), pow_succ]
    omega

def step (k B t : ℕ) := 2*((k+1)*t+B)
def reach (k B : ℕ) : ℕ → ℕ → ℕ
  | 0, t => t
  | n+1, t => reach k B n (step k B t)

private lemma vacant (k B n t : ℕ) (ds : List ℕ) (hn : ds.length < n) :
    ∃ r : ℕ, t ≤ r ∧ step k B r ≤ reach k B n t ∧
      ∀ v ∈ ds, v ≤ r ∨ step k B r < v := by
  have mono (s : ℕ) : s ≤ step k B s := by
    unfold step
    have := Nat.le_mul_of_pos_left s (by omega : 0 < k+1)
    omega
  have later (j s : ℕ) : s ≤ reach k B j s := by
    induction j generalizing s with
    | zero => exact le_refl _
    | succ j ih => exact le_trans (mono s) (ih _)
  induction n generalizing t ds with
  | zero => omega
  | succ n ih =>
    rw [reach]
    by_cases h : ∀ v ∈ ds, v ≤ t ∨ step k B t < v
    · exact ⟨t, le_refl _, later _ _, h⟩
    push_neg at h
    obtain ⟨v, hv, _, hr⟩ := h
    obtain ⟨r, rlo, rhi, clear⟩ := ih (step k B t) (ds.erase v) (by
      rw [List.length_erase_of_mem hv]
      have : ds ≠ [] := by intro he; rw [he] at hv; contradiction
      have : 0 < ds.length := List.length_pos_of_ne_nil this
      omega)
    refine ⟨r, le_trans (mono t) rlo, rhi, ?_⟩
    intro w hw
    by_cases eq : w = v
    · exact Or.inl (by omega)
    · exact clear _ ((List.mem_erase_of_ne eq).mpr hw)

def marks (f : Frame L x) : List ℕ := [f.off, f.off+2*f.e+2, L-f.a]

private theorem rounded (h : Frame L H) (ho : h.off = 0) (f : Frame L x)
    (hx : x < H) (t0 : 2 ≤ t) (ht : t ≤ G) (hl : 2*G ≤ L)
    (clear : ∀ i ∈ marks f, i ≤ t ∨ 2*G < i) :
    ∃ u, Point H (2^L) (2^(L-G)) (2^(L-t)) (2^(G-t)) x u := by
  have fl := f.len
  have cap := Nat.pow_le_pow_right (by decide : 0 < 2) (Nat.sub_le L f.off)
  have top := f.bounds
  have bad := noTop h ho f
  rcases clear f.off (by simp [marks]) with o | o
  · rcases clear (f.off+2*f.e+2) (by simp [marks]) with e | e
    · rcases clear (L-f.a) (by simp [marks]) with a | a
      · have dv := dvd_trans (Nat.pow_dvd_pow 2 (by omega : L-t ≤ f.a)) f.deadlineGrid
        exact ⟨x, hx, by omega, dv, ne_of_lt hx, Nat.le_add_right _ _, Nat.le_add_right _ _,
          fun _ => ⟨f.pos, le_rfl, Or.inl rfl⟩⟩
      · have dv := dvd_trans (Nat.pow_dvd_pow 2 (by omega : L-t ≤ 2*f.m+1+f.a))
          f.frameGrid
        have lo := Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : G-t ≤ f.m+f.a)
        have hi := Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : f.m+f.a+1 ≤ L-G)
        have l := f.innerLo
        have r := f.innerHi
        exact ⟨f.A, hx, by omega, dv, bad.2, by omega, by omega,
          fun _ => ⟨f.pos, by omega, Or.inr (by omega)⟩⟩
    · have dv := Nat.pow_dvd_pow 2 (by omega : L-t ≤ L-f.off)
      have lo := Nat.pow_le_pow_right (by decide : 0 < 2)
        (by omega : G-t ≤ f.e+2*f.m+1+f.a)
      have hi := Nat.pow_le_pow_right (by decide : 0 < 2)
        (by omega : f.e+2*f.m+1+f.a+1 ≤ L-G)
      have l := f.topLo
      have r := f.topHi
      exact ⟨2^(L-f.off), hx, cap, dv, bad.1, by omega, by omega,
        fun _ => ⟨f.pos, by omega, Or.inr (by omega)⟩⟩
  · have tiny := Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : L-f.off ≤ L-G)
    exact ⟨0, hx, Nat.zero_le _, dvd_zero _, ne_of_lt (by omega), by omega,
      by omega, fun h0 => False.elim (h0 rfl)⟩

/-- For any three shorter numerical values given by frames, a long target
deadline excludes both the two- and three-summand equalities. To test only
two, supply a duplicate of the first in the third slot. -/
theorem protectedArea {d k B L H x y z : ℕ} (hd : 2 ≤ d) (hk : k+1 = 2*d)
    (flt : FermatLastTheoremFor (k+1)) (hb : 4 * (coeff k + (k+1)) < 2^B)
    (h : Frame L H) (ho : h.off = 0) (pad : reach k B 10 (L-h.a) ≤ L)
    (f : Frame L x) (g : Frame L y) (j : Frame L z)
    (hx : x < H) (hy : y < H) (hz : z < H) :
    area d x + area d y ≠ area d H ∧
    area d x + area d y + area d z ≠ area d H := by
  obtain ⟨t, low, high, clear⟩ :=
    vacant k B 10 (L-h.a) (marks f ++ marks g ++ marks j) (by simp [marks])
  let G := (k+1)*t+B
  have tg : t ≤ G := by
    have := Nat.le_mul_of_pos_left t (by omega : 0 < k+1)
    unfold G
    omega
  have hl : 2*G ≤ L := le_trans high pad
  have room := h.len
  have t0 : 2 ≤ t := by omega
  have dh := dvd_trans (Nat.pow_dvd_pow 2 (by omega : L-t ≤ h.a)) h.deadlineGrid
  have cap : H ≤ 2^L := by
    have bh := h.bounds
    rw [ho, Nat.sub_zero] at bh
    omega
  obtain ⟨u, pu⟩ := rounded h ho f hx t0 tg hl
    (fun i hi => clear i (by simp [hi]))
  obtain ⟨v, pv⟩ := rounded h ho g hy t0 tg hl
    (fun i hi => clear i (by simp [hi]))
  obtain ⟨w, pw⟩ := rounded h ho j hz t0 tg hl
    (fun i hi => clear i (by simp [hi]))
  have p0 : Point H (2^L) (2^(L-G)) (2^(L-t)) (2^(G-t)) 0 0 :=
    ⟨h.pos, Nat.zero_le _, dvd_zero _, ne_of_lt h.pos, Nat.zero_le _, Nat.zero_le _,
      fun h0 => False.elim (h0 rfl)⟩
  obtain ⟨space, large⟩ := margins hb (show G = (k+1)*t+B from rfl) hl
  have test := @isolate d k H (2^L) (2^(L-G)) (2^(L-t)) (2^(G-t)) x y
  have two := @test 0 u v 0 hd hk flt h.pos cap (by positivity) dh space large pu pv p0
  have three := @test z u v w hd hk flt h.pos cap (by positivity) dh space large pu pv pw
  simpa [cost, ne_of_gt h.pos, ne_of_gt f.pos, ne_of_gt g.pos, ne_of_gt j.pos]
    using And.intro two three

#print axioms fromDigits
#print axioms protectedArea
end Deadline
