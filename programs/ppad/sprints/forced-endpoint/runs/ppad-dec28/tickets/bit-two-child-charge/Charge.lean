import Std

/- Counts of slots for one orientation. In a row T is assigned
   slots, A and I are active and inactive slots including those
   in the parent. B counts assigned slots from mixed children. -/
namespace Child.Cost

/-- If a repeated mixed child is split between two fields then
    even the larger share passes the row test. -/
theorem split (w t b : Nat) (width : w ≥ 2)
    (half : 2*b ≤ w+1) (other : t ≤ 2*w+b) :
    4*t+b ≤ 12*w := by omega

/-- For a two-weak-field nonblock use at most one outside charge z
    and a possible active excess e on an extended block. -/
theorem two (w t b a i s z e : Nat)
    (places : a+i = t)
    (slack : s+2*t+a+b = 10*w)
    (total : t ≤ 3*w) (mixed : b ≤ w ∨ t ≤ 2*w ∧ b ≤ t)
    (cases : 4*t+b ≤ 12*w ∨ a ≤ 2*w+e ∨ w ≤ z) :
    4*w+i ≤ 4*s+b+3*z+3*e := by omega

theorem one (w t b a i s : Nat)
    (places : a+i ≤ t+w)
    (slack : s+2*t+a+b = 6*w) (short : t ≤ w) (mixed : b ≤ t) :
    w+i ≤ s ∧ 2*w+i ≤ 4*s+b := by omega

/-- W is d*w. r = 2*d*w - T, q = 2*w+e - A. Missing
    nonweak local positions are counted by delta. -/
theorem ordinary (w W t a i s e r q delta : Nat)
    (binary : W ≤ 2*w)
    (missing : a+i+delta+W = t+2*w)
    (paid : t+r = 2*W)
    (active : a+q = 2*w+e)
    (slack : s = 2*r+q) :
    W+q = i+delta+r+e ∧ i ≤ 4*w ∧ i ≤ 2*w+q := by omega

theorem low (w W a i s cut : Nat) (binary : W ≤ 2*w)
    (capacity : i ≤ 4*w) (charge : s+a ≥ 2*w) (few : a ≤ cut) :
    2*W+i ≤ 4*s+4*cut := by omega

/-- Y is twice the width times the number of inactive gates.
    'loss' covers omitted or unpaid slots and the rounding of w.
    'exceptions' counts inactive slots outside the favoured blocks. -/
theorem high (Y Ih Io W q delta r e s loss exceptions : Nat)
    (inventory : 3*Y ≤ Ih+Io+loss)
    (bypass : Ih ≤ Y+q+exceptions)
    (rows : W+q = Ih+delta+r+e)
    (charge : s = 2*r+q) :
    2*W ≤ Io+s+2*delta+2*e+loss+3*exceptions := by omega

/-- H and O measure weak-name capacity in high and other rows.
    X counts nonargument positions of nonweak names. -/
theorem combine (H O I Sh So Sj X c u errH errO : Nat)
    (highRows : 2*H ≤ I+Sh+2*X+errH)
    (otherRows : 2*O+I ≤ 4*So+c+3*Sj+errO)
    (capacity : u ≤ H+O+X) :
    2*u + 3*Sh ≤ 4*(Sh+So)+c+3*Sj+4*X+errH+errO := by omega

/-- M = m*w, K = s*k. The two charges may come from
    different experiments on the same layout. The high-row
    term is retained for the near-equality consequence. -/
theorem length (M K nR nJ uR uJ c X S T Sh e₀ e₁ e₂ e₃ : Nat)
    (source : 6*K ≤ nR+nJ+e₀)
    (slotsR : nR+uR = 2*M)
    (slotsJ : nJ+uJ = 2*M)
    (first : 2*nR+c+S+4*X ≤ 2*M+4*uJ+e₁)
    (second : 2*nJ+T ≤ 2*M+4*uR+c+e₂)
    (extra : 2*uJ+3*Sh ≤ 4*S+c+3*T+4*X+e₃) :
    120*K + 3*Sh ≤ 66*M+20*e₀+4*e₁+3*e₂+e₃ := by omega

#print axioms split
#print axioms two
#print axioms one
#print axioms ordinary
#print axioms low
#print axioms high
#print axioms combine
#print axioms length
end Child.Cost
