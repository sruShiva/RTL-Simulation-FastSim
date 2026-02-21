// Simple ALU module
module simple_alu(
    input [7:0] a,
    input [7:0] b,
    input [1:0] op,
    output [15:0] result
);
    wire [8:0] sum;
    wire [15:0] product;
    
    // Instantiate adder
    simple_adder add_inst(.a(a), .b(b), .sum(sum));
    
    // Instantiate multiplier
    simple_multiplier mult_inst(.a(a), .b(b), .product(product));
    
    assign result = (op == 2'b00) ? sum :
                    (op == 2'b01) ? product :
                    16'b0;
endmodule

// Adder submodule
module simple_adder(
    input [7:0] a,
    input [7:0] b,
    output [8:0] sum
);
    assign sum = a + b;
endmodule

// Multiplier submodule
module simple_multiplier(
    input [7:0] a,
    input [7:0] b,
    output [15:0] product
);
    assign product = a * b;
endmodule

